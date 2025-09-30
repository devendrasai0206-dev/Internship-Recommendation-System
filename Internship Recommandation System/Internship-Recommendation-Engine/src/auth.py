from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Dict, Any
import uuid

import pandas as pd

from .utils import load_all_data, normalize_text


@dataclass
class User:
    id: str
    email: str
    name: Optional[str] = None


class AuthService:
    def __init__(self, candidates_df: Optional[pd.DataFrame] = None) -> None:
        if candidates_df is None:
            datasets = load_all_data()
            candidates_df = datasets["candidates"]
        self.candidates = candidates_df

    def authenticate(self, email: str, password: str) -> Optional[User]:
        email_n = normalize_text(email)
        for _, row in self.candidates.iterrows():
            if normalize_text(row.get("email")) == email_n and str(row.get("password")) == str(password):
                return User(
                    id=str(row.get("id", row.get("email"))),
                    email=str(row.get("email")),
                    name=row.get("name"),
                )
        return None

    def register(self, email: str, password: str, name: str, skills: str = "", sector_interest: str = "", location_pref: str = "") -> Optional[User]:
        """Register a new user and add them to the candidates dataframe"""
        email_n = normalize_text(email)
        
        # Check if user already exists
        for _, row in self.candidates.iterrows():
            if normalize_text(row.get("email")) == email_n:
                return None  # User already exists
        
        # Generate new user ID
        new_id = str(uuid.uuid4())
        
        # Create new user data
        new_user_data = {
            'id': new_id,
            'email': email,
            'password': password,
            'name': name,
            'skills': skills,
            'sector_interest': sector_interest,
            'location_pref': location_pref,
            'education': 'Bachelor\'s',
            'interenship_type': 'Full-time',
            'language': 'English'
        }
        
        # Add skills_list to the new user data
        from .utils import split_list
        new_user_data["skills_list"] = split_list(skills)
        
        # Add new user to candidates dataframe
        new_row = pd.DataFrame([new_user_data])
        self.candidates = pd.concat([self.candidates, new_row], ignore_index=True)
        
        # Ensure all candidates have skills_list column for the recommender
        if "skills_list" not in self.candidates.columns:
            self.candidates["skills_list"] = self.candidates["skills"].apply(split_list)
        
        return User(
            id=new_id,
            email=email,
            name=name
        )
    
    def get_user_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user data by ID.
        
        Args:
            user_id: User ID to retrieve
            
        Returns:
            User data dictionary or None if not found
        """
        try:
            # Find user by ID (try both exact match and string conversion)
            user_mask = (self.candidates["id"] == user_id) | (self.candidates["id"].astype(str) == str(user_id))
            
            if not user_mask.any():
                return None
            
            user_row = self.candidates[user_mask].iloc[0]
            return user_row.to_dict()
        except Exception as e:
            print(f"Error getting user by ID: {e}")
            return None

    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user data by email.
        
        Args:
            email: Email address to search for
            
        Returns:
            User data dictionary or None if not found
        """
        try:
            user_mask = self.candidates["email"] == email
            if not user_mask.any():
                return None
            
            user_row = self.candidates[user_mask].iloc[0]
            return user_row.to_dict()
        except Exception as e:
            print(f"Error getting user by email: {e}")
            return None

    def validate_email(self, email: str) -> bool:
        """Validate email format.
        
        Args:
            email: Email address to validate
            
        Returns:
            True if valid, False otherwise
        """
        import re
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(email_regex, email))

    def verify_password(self, password: str, hashed_password: str) -> bool:
        """Verify password against hash.
        
        Args:
            password: Plain text password
            hashed_password: Hashed password from database
            
        Returns:
            True if password matches, False otherwise
        """
        # For now, simple string comparison (in production, use proper hashing)
        return password == hashed_password

    def hash_password(self, password: str) -> str:
        """Hash password for storage.
        
        Args:
            password: Plain text password
            
        Returns:
            Hashed password
        """
        # For now, return as-is (in production, use proper hashing like bcrypt)
        return password

    def update_user_profile(self, user_id: str, skills: str = "", sector_interest: str = "", location_pref: str = "") -> bool:
        """Update user profile with questionnaire data"""
        try:
            print(f"DEBUG: Looking for user_id: {user_id}")
            print(f"DEBUG: Available IDs: {self.candidates['id'].tolist()[:10]}")
            print(f"DEBUG: Candidates shape: {self.candidates.shape}")
            
            # Find the user by ID (try both exact match and string conversion)
            user_mask = (self.candidates["id"] == user_id) | (self.candidates["id"].astype(str) == str(user_id))
            print(f"DEBUG: User mask found: {user_mask.any()}")
            
            if not user_mask.any():
                print(f"DEBUG: User not found in candidates")
                return False
            
            print(f"DEBUG: Updating user profile...")
            
            # Update the user's profile
            if skills:
                self.candidates.loc[user_mask, "skills"] = skills
                from .utils import split_list
                skills_list = split_list(skills)
                # Update skills_list for the specific user
                user_index = user_mask.idxmax()
                self.candidates.at[user_index, "skills_list"] = skills_list
                print(f"DEBUG: Updated skills: {skills}")
                print(f"DEBUG: Updated skills_list: {skills_list}")
            
            if sector_interest:
                self.candidates.loc[user_mask, "sector_interest"] = sector_interest
                print(f"DEBUG: Updated sector_interest: {sector_interest}")
            
            if location_pref:
                self.candidates.loc[user_mask, "location_pref"] = location_pref
                print(f"DEBUG: Updated location_pref: {location_pref}")
            
            print(f"DEBUG: Profile update completed successfully")
            return True
            
        except Exception as e:
            print(f"DEBUG: Error in update_user_profile: {e}")
            return False

    def update_user_profile_complete(
        self, 
        user_id: str, 
        name: str = "", 
        email: str = "", 
        skills: str = "", 
        sector_interest: str = "", 
        location_pref: str = "",
        new_password: Optional[str] = None
    ) -> bool:
        """Update complete user profile including personal info and password.
        
        Args:
            user_id: User ID to update
            name: New name
            email: New email
            skills: New skills
            sector_interest: New sector interest
            location_pref: New location preference
            new_password: New password (optional)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            print(f"DEBUG: Updating complete profile for user_id: {user_id}")
            
            # Find user by ID
            user_mask = (self.candidates["id"] == user_id) | (self.candidates["id"].astype(str) == str(user_id))
            
            if not user_mask.any():
                print(f"DEBUG: User not found for ID: {user_id}")
                return False
            
            user_index = user_mask.idxmax()
            
            # Update basic information
            if name:
                self.candidates.at[user_index, "name"] = name
                print(f"DEBUG: Updated name to: {name}")
            
            if email:
                self.candidates.at[user_index, "email"] = email
                print(f"DEBUG: Updated email to: {email}")
            
            # Update skills
            if skills:
                self.candidates.at[user_index, "skills"] = skills
                from .utils import split_list
                skills_list = split_list(skills)
                self.candidates.at[user_index, "skills_list"] = skills_list
                print(f"DEBUG: Updated skills to: {skills}")
                print(f"DEBUG: Updated skills_list to: {skills_list}")
            
            # Update sector interest
            if sector_interest:
                self.candidates.at[user_index, "sector_interest"] = sector_interest
                print(f"DEBUG: Updated sector_interest to: {sector_interest}")
            
            # Update location preference
            if location_pref:
                self.candidates.at[user_index, "location_pref"] = location_pref
                print(f"DEBUG: Updated location_pref to: {location_pref}")
            
            # Update password if provided
            if new_password:
                hashed_password = self.hash_password(new_password)
                self.candidates.at[user_index, "password"] = hashed_password
                print(f"DEBUG: Updated password")
            
            print(f"DEBUG: Complete profile update successful")
            return True
            
        except Exception as e:
            print(f"DEBUG: Error in update_user_profile_complete: {e}")
            return False


