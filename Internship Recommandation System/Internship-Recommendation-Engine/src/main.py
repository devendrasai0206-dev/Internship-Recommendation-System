from __future__ import annotations

import os
import uuid
import tempfile
from typing import Dict
from pathlib import Path
import re


import pandas as pd
from flask import Flask, redirect, render_template, request, session, url_for
from .ai_utils import suggest_goals_from_resume
from .utils import load_all_data, preprocess_data, split_list
from .auth import AuthService
from .recommender import recommend_for_candidate
from .resume_processor import process_resume_file


def create_app() -> Flask:
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")

    datasets = load_all_data()
    prepared = preprocess_data(
        datasets["candidates"],
        datasets["internships"],
        datasets["skills"],
        datasets["market"],
        datasets["education"],
    )

    auth = AuthService(prepared["candidates"])
    
    def get_updated_prepared_data():
        """Get prepared data with updated candidates from auth service"""
        updated_prepared = prepared.copy()
        updated_prepared["candidates"] = auth.candidates
        return updated_prepared

    @app.route("/")
    def home():
        # Always redirect to login page first
        return redirect(url_for("login"))

    def build_resume_text(user_row):
        fields = ["summary", "skills", "experience", "projects", "education", "certifications", "personal_info"]
        resume_text_parts = []

        for field in fields:
            if field in user_row and user_row[field].values[0]:
                resume_text_parts.append(str(user_row[field].values[0]))

        return "\n".join(resume_text_parts)
    
    
    @app.route("/dashboard")
    def dashboard():
        if "user_id" not in session:
            return redirect(url_for("login"))

        user_id = session["user_id"]
        
        # Get AI suggestions from session (generated during login)
        ai_goal_suggestion = session.get("ai_goal_suggestion")
        
        # If not in session, generate it from database resume
        if not ai_goal_suggestion:
            try:
                # Fetch user's resume from database
                user = User.query.get(user_id)
                
                if user and user.resume_text:
                    # Generate suggestions using rule-based system
                    from ai_utils import suggest_goals_from_resume
                    ai_goal_suggestion = suggest_goals_from_resume(user.resume_text)
                    
                    # Store in session for future use
                    session["ai_goal_suggestion"] = ai_goal_suggestion
                else:
                    ai_goal_suggestion = "No resume found. Please upload your resume to get career suggestions."
                    
            except Exception as e:
                ai_goal_suggestion = f"Error generating suggestions: {str(e)}"
        
        return render_template("index.html", ai_goal_suggestion=ai_goal_suggestion)





    # --- LOGIN ROUTE ---
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            # Get form data
            name = request.form.get('name', '').strip()
            email = request.form.get('email', '').strip()
            password = request.form.get('password', '')
            confirm_password = request.form.get('confirm_password', '')
            skills_list = request.form.getlist('skills')
            sector_interest = request.form.get('sector_interest', '').strip()
            location_pref = request.form.get('location_pref', '').strip()

            # --- Validation ---
            if not name or not email or not password:
                return render_template('login.html', error='Please fill in all required fields')

            if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
                return render_template('login.html', error='Please enter a valid email address')

            if len(password) < 6:
                return render_template('login.html', error='Password must be at least 6 characters long')

            if password != confirm_password:
                return render_template('login.html', error='Passwords do not match')

            # Validate resume
            if 'resume' not in request.files:
                return render_template('login.html', error='Resume upload is required')

            resume_file = request.files['resume']
            if not resume_file or not resume_file.filename:
                return render_template('login.html', error='Please upload your resume')

            allowed_extensions = {'.pdf', '.doc', '.docx'}
            file_ext = Path(resume_file.filename).suffix.lower()
            if file_ext not in allowed_extensions:
                return render_template('login.html', error='Please upload a PDF, DOC, or DOCX file')

            # --- Process Resume ---
            resume_text = ''
            with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as tmp_file:
                resume_file.save(tmp_file.name)
                try:
                    resume_result = process_resume_file(tmp_file.name)
                    print(f"DEBUG: Resume processing result: {resume_result}")
                    if resume_result['success']:
                        resume_text = resume_result.get('text', '')
                except Exception as e:
                    print(f"Error processing resume: {e}")
                finally:
                    try: os.unlink(tmp_file.name)
                    except: pass

            # Prepare user skills
            user_skills = ', '.join(skills_list) if skills_list else ''

            # Generate AI suggestion based on resume
            ai_suggestion = None
            if resume_text:
                ai_suggestion = suggest_goals_from_resume(resume_text)

            # Check if user exists
            existing_user = auth.get_user_by_email(email)
            if existing_user:
                return render_template('login.html', error='An account with this email already exists. Please login instead.')

            # --- Register new user ---
            user = auth.register(email, password, name)
            if user:
                # Update profile with selected skills
                auth.update_user_profile(user.id, user_skills, sector_interest, location_pref)

                # ✅ Save AI suggestion in dataset for persistence
                if ai_suggestion:
                    auth.candidates.loc[auth.candidates["id"] == user.id, "goal_suggestion"] = ai_suggestion

                # --- Set session ---
                session['user_id'] = user.id
                session['user_email'] = email
                session['user_name'] = name
                session['user_skills'] = user_skills
                session['user_location'] = location_pref
                session['sector_interest'] = sector_interest
                session['ai_goal_suggestion'] = ai_suggestion

                return redirect(url_for('dashboard'))

            return render_template('login.html', error='Failed to create account. Please try again.')

        return render_template('login.html')


    @app.route("/roadmap")
    def roadmap():
        if "user_id" not in session:
            return redirect(url_for("login"))

        user_id = session["user_id"]

        # 1️⃣ Try session first
        ai_goal_suggestion = session.get("ai_goal_suggestion")

        # 2️⃣ Fallback: get from dataset
        if not ai_goal_suggestion:
            try:
                user = auth.get_user_by_id(user_id)
                if user:
                    ai_goal_suggestion = user.get("goal_suggestion")  # get from dataset
                    if not ai_goal_suggestion and user.get("resume_text"):
                        ai_goal_suggestion = suggest_goals_from_resume(user["resume_text"])
                        # save back to dataset for future
                        auth.candidates.loc[auth.candidates["id"] == user_id, "goal_suggestion"] = ai_goal_suggestion

                    # store in session
                    session["ai_goal_suggestion"] = ai_goal_suggestion
            except Exception as e:
                print(f"DEBUG: Roadmap generation error: {e}")
                ai_goal_suggestion = f"Error generating suggestions: {str(e)}"

        # 3️⃣ If still empty
        if not ai_goal_suggestion:
            ai_goal_suggestion = "No suggestions found. Please update your skills or resume."

        return render_template("roadmap.html", ai_goal_suggestion=ai_goal_suggestion)


    @app.route("/login-existing", methods=["GET", "POST"])
    def login_existing():
        """Simple login for existing users"""
        if request.method == "POST":
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "")
            print(f"DEBUG: Attempting login for email: {email}")
            print(f"DEBUG: Password length: {(password)}")
            # Validate required fields
            if not email or not password:
                return render_template("login_existing.html", error="Please fill in all required fields")
            
            # Validate email format
            import re
            email_pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
            if not re.match(email_pattern, email):
                return render_template("login_existing.html", error="Please enter a valid email address")
            
            # Validate password strength
            if len(password) < 6:
                return render_template("login_existing.html", error="Password must be at least 6 characters long")
            
            user = auth.authenticate(email, password)
            if user:
                session["user_id"] = user.id
                session["user_email"] = user.email
                session["user_name"] = user.name or user.email
                return redirect(url_for("dashboard"))
            return render_template("login_existing.html", error="Invalid credentials")
        return render_template("login_existing.html")

    @app.route("/questionnaire", methods=["GET", "POST"])
    def questionnaire():
        if "user_id" not in session:
            return redirect(url_for("login"))
        
        if request.method == "POST":
            user_id = session["user_id"]
            user_email = session.get("user_email", "")
            
            # Get selected skills
            skills_list = request.form.getlist("skills")
            skills = ", ".join(skills_list)
            
            # Get selected sectors
            sector_list = request.form.getlist("sector_interest")
            sector_interest = ", ".join(sector_list)
            
            # Get location preference
            location_pref = request.form.get("location_pref", "")
            
            print(f"DEBUG: Processing questionnaire for user_id: {user_id}")
            print(f"DEBUG: Skills: {skills}")
            print(f"DEBUG: Sector interest: {sector_interest}")
            print(f"DEBUG: Location pref: {location_pref}")
            
            # Try multiple approaches to find and update the user
            success = False
            
            # Approach 1: Try to find by user_id
            if not success:
                try:
                    success = auth.update_user_profile(user_id, skills, sector_interest, location_pref)
                    print(f"DEBUG: Update by user_id success: {success}")
                except Exception as e:
                    print(f"DEBUG: Update by user_id failed: {e}")
            
            # Approach 2: Try to find by email
            if not success and user_email:
                try:
                    print(f"DEBUG: Trying to find user by email: {user_email}")
                    user_mask = auth.candidates["email"] == user_email
                    if user_mask.any():
                        print(f"DEBUG: Found user by email, updating profile")
                        # Update the user's profile directly
                        if skills:
                            auth.candidates.loc[user_mask, "skills"] = skills
                            from .utils import split_list
                            skills_list = split_list(skills)
                            user_index = user_mask.idxmax()
                            auth.candidates.at[user_index, "skills_list"] = skills_list
                        
                        if sector_interest:
                            auth.candidates.loc[user_mask, "sector_interest"] = sector_interest
                        
                        if location_pref:
                            auth.candidates.loc[user_mask, "location_pref"] = location_pref
                        
                        success = True
                        print(f"DEBUG: Update by email success: {success}")
                except Exception as e:
                    print(f"DEBUG: Update by email failed: {e}")
            
            # Approach 3: Create a new user entry if all else fails
            if not success:
                try:
                    print(f"DEBUG: Creating new user entry as fallback")
                    from .utils import split_list
                    import uuid
                    
                    # Create new user data
                    new_user_data = {
                        'id': str(uuid.uuid4()),
                        'email': user_email,
                        'password': 'temp_password',
                        'name': session.get("user_name", "User"),
                        'skills': skills,
                        'sector_interest': sector_interest,
                        'location_pref': location_pref,
                        'education': 'Bachelor\'s',
                        'interenship_type': 'Full-time',
                        'language': 'English',
                        'skills_list': split_list(skills)
                    }
                    
                    # Add new user to candidates dataframe
                    new_row = pd.DataFrame([new_user_data])
                    auth.candidates = pd.concat([auth.candidates, new_row], ignore_index=True)
                    
                    # Update session with new user ID
                    session["user_id"] = new_user_data['id']
                    success = True
                    print(f"DEBUG: Created new user entry: {success}")
                except Exception as e:
                    print(f"DEBUG: Create new user failed: {e}")
            
            if success:
                # Update prepared data
                prepared["candidates"] = auth.candidates
                print(f"DEBUG: Profile update successful, redirecting to home")
                return redirect(url_for("dashboard"))
            else:
                print(f"DEBUG: All update methods failed")
                return render_template("questionnaire.html", error="Failed to update profile. Please try again.")
        
        return render_template("questionnaire.html")

        

    @app.route("/settings", methods=["GET", "POST"])
    def settings():
        if "user_id" not in session:
            return redirect(url_for("login"))
        
        user_id = session["user_id"]
        
        # Get current user data
        user_data = auth.get_user_by_id(user_id)
        if not user_data:
            return redirect(url_for("login"))
        
        if request.method == "POST":
            # Get form data
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            skills_list = request.form.getlist("skills")
            skills = ", ".join(skills_list)
            sector_list = request.form.getlist("sector_interest")
            sector_interest = ", ".join(sector_list)
            location_pref = request.form.get("location_pref", "").strip()
            
            # Password change fields
            current_password = request.form.get("current_password", "").strip()
            new_password = request.form.get("new_password", "").strip()
            confirm_password = request.form.get("confirm_password", "").strip()
            
            # Validate required fields
            if not name or not email:
                return render_template("settings.html", user=user_data, error="Name and email are required.")
            
            # Validate email format
            if not auth.validate_email(email):
                return render_template("settings.html", user=user_data, error="Please enter a valid email address.")
            
            # Check if email is already taken by another user
            existing_user = auth.get_user_by_email(email)
            if existing_user and str(existing_user.get("id")) != str(user_id):
                return render_template("settings.html", user=user_data, error="This email is already taken by another user.")
            
            # Handle password change
            password_error = None
            if current_password or new_password or confirm_password:
                if not current_password:
                    password_error = "Please enter your current password to change it."
                elif not new_password:
                    password_error = "Please enter a new password."
                elif new_password != confirm_password:
                    password_error = "New passwords do not match."
                elif len(new_password) < 6:
                    password_error = "New password must be at least 6 characters long."
                elif not auth.verify_password(current_password, user_data.get("password", "")):
                    password_error = "Current password is incorrect."
            
            if password_error:
                return render_template("settings.html", user=user_data, error=password_error)
            
            # Update user profile
            success = auth.update_user_profile_complete(
                user_id=user_id,
                name=name,
                email=email,
                skills=skills,
                sector_interest=sector_interest,
                location_pref=location_pref,
                new_password=new_password if new_password else None
            )
            
            if success:
                # Update prepared data
                prepared["candidates"] = auth.candidates
                return render_template("settings.html", user=auth.get_user_by_id(user_id), success="Profile updated successfully!")
            else:
                return render_template("settings.html", user=user_data, error="Failed to update profile. Please try again.")
        
        return render_template("settings.html", user=user_data)

    @app.route("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))
    @app.route("/recommendations")
    def recommendations():
        if "user_id" not in session:
            return redirect(url_for("login"))

        user_id = session["user_id"]

        # Get updated prepared data with current auth candidates
        updated_prepared = get_updated_prepared_data()

        # Get user's location preference for filtering
        user_location = session.get("user_location", "")
        results = recommend_for_candidate(user_id, updated_prepared, top_k=5, location_filter=user_location)

        # Get user skills for skill matching visualization
        user_data = auth.get_user_by_id(user_id)
        user_skills = user_data.get("skills", "") if user_data else ""
        session["user_skills"] = user_skills

        # AI goal suggestion if user has no skills
        ai_goal_suggestion = ""
        try:
            if not user_skills.strip():
                resume_text = user_data.get("resume_text", "") if user_data else ""
                if resume_text:
                    ai_goal_suggestion = suggest_goals_from_resume(resume_text)
                    print(f"DEBUG: AI goal suggestion generated for user {user_id}: {ai_goal_suggestion}")
        except Exception as e:
            print(f"DEBUG: AI goal suggestion failed: {e}")
            ai_goal_suggestion = ""

        # Convert to dicts for template
        recs = []
        for r in results:
            # Convert stipend to number if possible
            stipend_value = r.stipend
            if stipend_value is not None:
                try:
                    if isinstance(stipend_value, str):
                        stipend_value = float(stipend_value.replace(',', '').replace('₹', '').strip())
                except (ValueError, AttributeError):
                    stipend_value = str(stipend_value)

            recs.append({
                "id": r.internship_id,
                "title": r.title,
                "company": r.company,
                "sector": r.sector,
                "location": r.location,
                "score": float(r.score) if r.score is not None else 0.0,
                "reasons": r.reasons,
                "required_skills": r.required_skills,
                "stipend": stipend_value,
                "duration": r.duration,
                "description": r.description,
            })

        return render_template(
            "results.html",
            recommendations=recs,
            ai_goal_suggestion=ai_goal_suggestion
        )


    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)


