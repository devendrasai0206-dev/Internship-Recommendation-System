#!/usr/bin/env python3
"""
Comprehensive dataset update script for the Internship Recommendation Engine.
Updates all datasets to align with the new location categories and enhanced features.
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import uuid

def create_updated_candidate_details():
    """Create updated candidate details with enhanced information."""
    
    # Sample data for candidates
    candidates_data = []
    
    # Indian cities for remote work
    indian_cities = [
        "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", 
        "Pune", "Ahmedabad", "Jaipur", "Surat", "Lucknow", "Kanpur", 
        "Nagpur", "Indore", "Thane", "Bhopal", "Visakhapatnam", "Patna", 
        "Vadodara", "Ghaziabad", "Ludhiana", "Agra", "Nashik", "Faridabad", 
        "Meerut", "Rajkot", "Varanasi", "Srinagar", "Aurangabad", "Navi Mumbai"
    ]
    
    # US cities for on-site work
    us_cities = [
        "New York", "San Francisco", "Los Angeles", "Chicago", "Boston", 
        "Seattle", "Austin", "Denver", "Miami", "Atlanta", "Dallas", 
        "Phoenix", "Philadelphia", "Detroit", "Minneapolis", "Portland", 
        "Las Vegas", "Nashville", "Orlando", "Tampa", "Charlotte", "Raleigh"
    ]
    
    # Hybrid options
    hybrid_options = ["Hybrid", "Hybrid-India", "Hybrid-US", "Hybrid-Global"]
    
    # Skills combinations
    skill_sets = [
        "Python, Machine Learning, Data Analysis, SQL, Pandas, NumPy",
        "JavaScript, React, Node.js, HTML, CSS, MongoDB, Express.js",
        "Java, Spring Boot, MySQL, Git, Docker, AWS, Microservices",
        "Python, Django, PostgreSQL, Redis, Celery, REST API, Linux",
        "C++, Data Structures, Algorithms, Competitive Programming, Git",
        "Python, Flask, SQLite, HTML, CSS, JavaScript, Bootstrap",
        "R, Statistics, Data Visualization, Tableau, Power BI, Excel",
        "Python, TensorFlow, Keras, OpenCV, Computer Vision, Deep Learning",
        "JavaScript, Angular, TypeScript, RxJS, Material UI, Firebase",
        "Python, FastAPI, PostgreSQL, Docker, Kubernetes, CI/CD",
        "Java, Android Development, Kotlin, XML, Firebase, REST API",
        "Swift, iOS Development, Xcode, Core Data, UIKit, SwiftUI",
        "Python, Scikit-learn, Pandas, Jupyter, Matplotlib, Seaborn",
        "JavaScript, Vue.js, Vuex, Axios, Element UI, Webpack",
        "C#, .NET Core, Entity Framework, SQL Server, Azure, Visual Studio",
        "Python, Django REST, Celery, Redis, PostgreSQL, Docker",
        "Go, Gin, GORM, PostgreSQL, Docker, Kubernetes, Microservices",
        "PHP, Laravel, MySQL, Composer, Blade, Eloquent ORM",
        "Ruby, Rails, PostgreSQL, RSpec, Capybara, Heroku",
        "Python, Selenium, Pytest, Jenkins, GitLab CI, Test Automation"
    ]
    
    # Sectors
    sectors = [
        "Technology", "Finance", "Healthcare", "Education", "Marketing", 
        "Consulting", "E-commerce", "Manufacturing", "Media", "Non-profit", 
        "Government", "Startup", "Research"
    ]
    
    # Education levels
    education_levels = [
        "B.Tech", "B.E", "B.Sc", "B.Com", "BBA", "BCA", "BA", "B.Pharm",
        "M.Tech", "M.E", "M.Sc", "M.Com", "MBA", "MCA", "MA", "M.Pharm",
        "Ph.D", "Post Graduate", "Diploma", "Certificate"
    ]
    
    # Languages
    languages = ["English", "Hindi", "English, Hindi", "English, Hindi, Regional"]
    
    # Internship types
    internship_types = ["Paid", "Unpaid", "Stipend", "Any"]
    
    # Generate 100 candidates
    for i in range(100):
        candidate_id = f"CAND-{str(i+1).zfill(3)}"
        
        # Random location preference
        location_pref = random.choice(
            ["Remote"] + indian_cities + us_cities + hybrid_options
        )
        
        # Random sector interest
        sector_interest = random.choice(sectors)
        
        # Random skills
        skills = random.choice(skill_sets)
        
        # Random education
        education = random.choice(education_levels)
        
        # Random internship type
        internship_type = random.choice(internship_types)
        
        # Random language
        language = random.choice(languages)
        
        candidates_data.append({
            "Candidate_ID": candidate_id,
            "Education": education,
            "Skills": skills,
            "Sector_interest": sector_interest,
            "Location_Pref": location_pref,
            "Interenship_Type": internship_type,
            "Language": language
        })
    
    return pd.DataFrame(candidates_data)

def create_updated_internship_details():
    """Create updated internship details with enhanced information."""
    
    internships_data = []
    
    # Indian cities for remote work
    indian_cities = [
        "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", 
        "Pune", "Ahmedabad", "Jaipur", "Surat", "Lucknow", "Kanpur", 
        "Nagpur", "Indore", "Thane", "Bhopal", "Visakhapatnam", "Patna", 
        "Vadodara", "Ghaziabad", "Ludhiana", "Agra", "Nashik", "Faridabad", 
        "Meerut", "Rajkot", "Varanasi", "Srinagar", "Aurangabad", "Navi Mumbai"
    ]
    
    # US cities for on-site work
    us_cities = [
        "New York", "San Francisco", "Los Angeles", "Chicago", "Boston", 
        "Seattle", "Austin", "Denver", "Miami", "Atlanta", "Dallas", 
        "Phoenix", "Philadelphia", "Detroit", "Minneapolis", "Portland", 
        "Las Vegas", "Nashville", "Orlando", "Tampa", "Charlotte", "Raleigh"
    ]
    
    # Internship titles
    titles = [
        "Software Development Intern", "Data Science Intern", "Web Development Intern",
        "Mobile App Development Intern", "UI/UX Design Intern", "Digital Marketing Intern",
        "Business Analyst Intern", "Financial Analyst Intern", "Research Intern",
        "Product Management Intern", "DevOps Intern", "Cloud Computing Intern",
        "Machine Learning Intern", "AI Research Intern", "Cybersecurity Intern",
        "Database Administrator Intern", "Network Engineer Intern", "QA Testing Intern",
        "Content Writing Intern", "Social Media Marketing Intern", "Sales Intern",
        "Human Resources Intern", "Operations Intern", "Supply Chain Intern",
        "Healthcare IT Intern", "EdTech Intern", "FinTech Intern", "E-commerce Intern",
        "Blockchain Intern", "IoT Intern", "AR/VR Intern", "Game Development Intern"
    ]
    
    # Companies
    companies = [
        "TechCorp Solutions", "DataFlow Analytics", "WebCraft Studios", "MobileFirst Inc",
        "DesignHub Creative", "DigitalBoost Marketing", "BusinessLogic Corp", "FinancePro Ltd",
        "ResearchLabs Inc", "ProductVision Co", "CloudScale Technologies", "AIImpact Labs",
        "SecureNet Systems", "DataBase Dynamics", "NetworkNexus", "QualityAssure Pro",
        "ContentCraft Studio", "SocialMedia Masters", "SalesForce Dynamics", "HR Solutions Inc",
        "OperationsPro Ltd", "SupplyChain Optimizers", "HealthTech Innovations", "EduTech Solutions",
        "FinTech Pioneers", "E-commerce Giants", "Blockchain Builders", "IoT Innovators",
        "ARVR Studios", "GameCraft Studios", "StartupX", "InnovationHub", "TechGiant Inc",
        "FutureTech Corp", "NextGen Solutions", "DigitalTransformation Co", "SmartSystems Ltd"
    ]
    
    # Sectors
    sectors = [
        "Technology", "Finance", "Healthcare", "Education", "Marketing", 
        "Consulting", "E-commerce", "Manufacturing", "Media", "Non-profit", 
        "Government", "Startup", "Research"
    ]
    
    # Required skills
    required_skills = [
        "Python, JavaScript, React, Node.js, SQL, Git",
        "Python, Machine Learning, Data Analysis, Pandas, NumPy, Scikit-learn",
        "Java, Spring Boot, MySQL, REST API, Microservices, Docker",
        "HTML, CSS, JavaScript, React, Bootstrap, Responsive Design",
        "Figma, Adobe XD, Sketch, User Research, Wireframing, Prototyping",
        "Google Analytics, Facebook Ads, SEO, Content Marketing, Social Media",
        "Excel, PowerPoint, SQL, Tableau, Business Analysis, Communication",
        "Financial Modeling, Excel, VBA, Accounting, Risk Analysis",
        "Research Methodology, Data Collection, Statistical Analysis, Report Writing",
        "Product Strategy, User Stories, Agile, Scrum, Market Research",
        "Docker, Kubernetes, AWS, CI/CD, Linux, Monitoring",
        "Python, TensorFlow, Keras, Deep Learning, Computer Vision",
        "Python, Flask, Django, PostgreSQL, Redis, Celery",
        "C++, Data Structures, Algorithms, Competitive Programming",
        "Android, Kotlin, Java, XML, Firebase, REST API",
        "iOS, Swift, Xcode, Core Data, UIKit, SwiftUI",
        "Python, Scikit-learn, Pandas, Jupyter, Matplotlib",
        "JavaScript, Vue.js, Vuex, Axios, Element UI",
        "C#, .NET Core, Entity Framework, SQL Server",
        "Go, Gin, GORM, PostgreSQL, Microservices"
    ]
    
    # Eligibility requirements
    eligibility_options = [
        "Bachelor's degree in Computer Science or related field",
        "Master's degree in Data Science or Statistics",
        "Bachelor's degree in Engineering or Technology",
        "Bachelor's degree in Business Administration",
        "Bachelor's degree in Design or Fine Arts",
        "Bachelor's degree in Marketing or Communications",
        "Bachelor's degree in Finance or Economics",
        "Bachelor's degree in any field with relevant experience",
        "High school diploma with coding bootcamp completion",
        "Currently enrolled in Bachelor's program",
        "Currently enrolled in Master's program",
        "Ph.D. student in relevant field"
    ]
    
    # Duration options
    durations = ["2 months", "3 months", "6 months", "1 year", "Flexible"]
    
    # Language requirements
    languages = ["English", "Hindi", "English, Hindi", "English, Hindi, Regional"]
    
    # Generate 150 internships
    for i in range(150):
        internship_id = f"INT-{str(i+1).zfill(3)}"
        
        # Random title
        title = random.choice(titles)
        
        # Random company
        company = random.choice(companies)
        
        # Random sector
        sector = random.choice(sectors)
        
        # Random required skills
        required_skill = random.choice(required_skills)
        
        # Random eligibility
        eligibility = random.choice(eligibility_options)
        
        # Random location (mix of remote, Indian cities, US cities)
        location_choice = random.choice(["remote", "indian", "us"])
        if location_choice == "remote":
            location = "Remote"
        elif location_choice == "indian":
            location = random.choice(indian_cities)
        else:
            location = random.choice(us_cities)
        
        # Mode based on location
        if location == "Remote":
            mode = "Remote"
        else:
            mode = random.choice(["On-site", "Hybrid", "Remote"])
        
        # Random duration
        duration = random.choice(durations)
        
        # Random stipend based on sector and location
        base_stipend = random.randint(10000, 50000)
        if location in us_cities:
            base_stipend = random.randint(2000, 8000)  # USD equivalent
        elif location == "Remote":
            base_stipend = random.randint(15000, 60000)
        
        stipend = f"₹{base_stipend:,}" if location != "Remote" or random.choice([True, False]) else f"${base_stipend:,}"
        
        # Random language
        language = random.choice(languages)
        
        internships_data.append({
            "Internship_ID": internship_id,
            "Title": title,
            "Company": company,
            "Sector": sector,
            "Required_Skills": required_skill,
            "Eligibility": eligibility,
            "Location": location,
            "Mode": mode,
            "Duration": duration,
            "Stipend (₹ per month)": stipend,
            "Language": language
        })
    
    return pd.DataFrame(internships_data)

def create_updated_skills_details():
    """Create updated skills details with comprehensive skill mapping."""
    
    skills_data = []
    
    # Sector to skills mapping
    sector_skills_mapping = {
        "Technology": [
            "Python", "JavaScript", "Java", "C++", "C#", "Go", "Rust", "Swift", "Kotlin",
            "React", "Angular", "Vue.js", "Node.js", "Express.js", "Django", "Flask", "Spring Boot",
            "HTML", "CSS", "Bootstrap", "Tailwind CSS", "Sass", "Less",
            "SQL", "MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch",
            "Git", "GitHub", "GitLab", "Docker", "Kubernetes", "AWS", "Azure", "GCP",
            "Linux", "Windows", "macOS", "CI/CD", "Jenkins", "GitLab CI", "GitHub Actions",
            "REST API", "GraphQL", "Microservices", "Agile", "Scrum", "Kanban"
        ],
        "Finance": [
            "Excel", "VBA", "SQL", "Python", "R", "SAS", "Tableau", "Power BI", "QlikView",
            "Financial Modeling", "Risk Analysis", "Portfolio Management", "Derivatives",
            "Accounting", "GAAP", "IFRS", "Auditing", "Taxation", "Compliance",
            "Bloomberg Terminal", "Reuters", "FactSet", "Morningstar", "Yahoo Finance",
            "Quantitative Analysis", "Statistical Analysis", "Time Series Analysis",
            "Machine Learning", "Deep Learning", "Algorithmic Trading", "FinTech"
        ],
        "Healthcare": [
            "Python", "R", "SQL", "SAS", "SPSS", "Stata", "MATLAB", "JMP",
            "Electronic Health Records (EHR)", "HL7", "FHIR", "DICOM", "PACS",
            "Clinical Data Management", "CDISC", "MedDRA", "WHO Drug", "Medical Coding",
            "Healthcare Analytics", "Population Health", "Epidemiology", "Biostatistics",
            "Machine Learning", "Deep Learning", "Computer Vision", "Natural Language Processing",
            "Healthcare IT", "HIPAA Compliance", "FDA Regulations", "Clinical Trials"
        ],
        "Education": [
            "Python", "R", "SQL", "Excel", "PowerPoint", "Google Workspace", "Microsoft Office",
            "Learning Management Systems (LMS)", "Moodle", "Canvas", "Blackboard", "Schoology",
            "Educational Technology", "E-learning", "Online Learning", "Blended Learning",
            "Instructional Design", "Curriculum Development", "Assessment Design", "Rubric Creation",
            "Data Analysis", "Educational Research", "Statistical Analysis", "Survey Design",
            "Content Creation", "Video Production", "Graphic Design", "Web Development",
            "Student Information Systems", "Gradebook Management", "Academic Advising"
        ],
        "Marketing": [
            "Google Analytics", "Google Ads", "Facebook Ads", "Instagram Marketing", "LinkedIn Marketing",
            "SEO", "SEM", "Content Marketing", "Email Marketing", "Social Media Marketing",
            "HubSpot", "Salesforce", "Marketo", "Pardot", "Mailchimp", "Constant Contact",
            "Adobe Creative Suite", "Photoshop", "Illustrator", "InDesign", "Premiere Pro",
            "Canva", "Figma", "Sketch", "InVision", "Marvel", "Principle",
            "Data Analysis", "Excel", "Google Data Studio", "Tableau", "Power BI",
            "A/B Testing", "Conversion Optimization", "Customer Journey Mapping",
            "Brand Management", "Product Marketing", "Digital Strategy", "Growth Hacking"
        ],
        "Consulting": [
            "Excel", "PowerPoint", "Word", "Google Workspace", "Microsoft Office",
            "Data Analysis", "Statistical Analysis", "Financial Modeling", "VBA", "SQL",
            "Tableau", "Power BI", "Google Data Studio", "R", "Python", "SAS",
            "Project Management", "Agile", "Scrum", "Kanban", "Waterfall",
            "Process Improvement", "Six Sigma", "Lean", "Kaizen", "Value Stream Mapping",
            "Business Analysis", "Requirements Gathering", "Stakeholder Management",
            "Change Management", "Organizational Development", "Strategic Planning",
            "Market Research", "Competitive Analysis", "SWOT Analysis", "PEST Analysis"
        ],
        "E-commerce": [
            "Python", "JavaScript", "PHP", "Java", "C#", "Go", "Ruby",
            "React", "Angular", "Vue.js", "Node.js", "Express.js", "Laravel", "Django",
            "HTML", "CSS", "Bootstrap", "Tailwind CSS", "Sass", "Less",
            "SQL", "MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch",
            "Shopify", "WooCommerce", "Magento", "PrestaShop", "OpenCart", "BigCommerce",
            "Payment Gateways", "Stripe", "PayPal", "Square", "Razorpay", "PayU",
            "Inventory Management", "Order Management", "Supply Chain Management",
            "Digital Marketing", "SEO", "SEM", "Social Media Marketing", "Email Marketing",
            "Analytics", "Google Analytics", "Adobe Analytics", "Mixpanel", "Amplitude"
        ],
        "Manufacturing": [
            "AutoCAD", "SolidWorks", "CATIA", "Inventor", "Fusion 360", "Creo",
            "MATLAB", "Simulink", "LabVIEW", "Python", "R", "C++", "C#",
            "PLC Programming", "Ladder Logic", "SCADA", "HMI", "DCS", "MES",
            "Six Sigma", "Lean Manufacturing", "5S", "Kaizen", "TPM", "SMED",
            "Quality Control", "Statistical Process Control", "SPC", "Control Charts",
            "ISO 9001", "ISO 14001", "ISO 45001", "IATF 16949", "AS9100",
            "Supply Chain Management", "Logistics", "Inventory Management", "MRP", "ERP",
            "Project Management", "Gantt Charts", "Critical Path Method", "PERT"
        ],
        "Media": [
            "Adobe Creative Suite", "Photoshop", "Illustrator", "InDesign", "Premiere Pro", "After Effects",
            "Final Cut Pro", "DaVinci Resolve", "Avid Media Composer", "Pro Tools", "Logic Pro",
            "Canva", "Figma", "Sketch", "InVision", "Marvel", "Principle",
            "Content Management Systems", "WordPress", "Drupal", "Joomla", "Squarespace",
            "Social Media Platforms", "Facebook", "Instagram", "Twitter", "LinkedIn", "TikTok", "YouTube",
            "Video Production", "Cinematography", "Photography", "Lighting", "Sound Design",
            "Content Strategy", "Brand Management", "Digital Marketing", "SEO", "Analytics",
            "Journalism", "Writing", "Editing", "Proofreading", "Fact-checking"
        ],
        "Non-profit": [
            "Microsoft Office", "Excel", "PowerPoint", "Word", "Google Workspace",
            "Donor Management", "Salesforce", "Raiser's Edge", "DonorPerfect", "Kindful",
            "Grant Writing", "Proposal Writing", "Fundraising", "Event Planning", "Volunteer Management",
            "Social Media Marketing", "Content Creation", "Email Marketing", "Website Management",
            "Data Analysis", "Survey Design", "Program Evaluation", "Impact Measurement",
            "Project Management", "Budget Management", "Financial Reporting", "Compliance",
            "Community Outreach", "Advocacy", "Public Relations", "Crisis Communication",
            "Volunteer Coordination", "Training Development", "Capacity Building"
        ],
        "Government": [
            "Microsoft Office", "Excel", "PowerPoint", "Word", "Google Workspace",
            "Project Management", "Agile", "Scrum", "Waterfall", "PRINCE2", "PMP",
            "Data Analysis", "Statistical Analysis", "SQL", "Python", "R", "SAS",
            "Policy Analysis", "Research", "Report Writing", "Briefing Preparation",
            "Budget Management", "Financial Planning", "Cost-Benefit Analysis", "ROI Analysis",
            "Compliance", "Regulatory Affairs", "Legal Research", "Risk Assessment",
            "Stakeholder Management", "Public Relations", "Crisis Communication", "Media Relations",
            "Program Evaluation", "Performance Measurement", "Outcome Assessment", "Impact Analysis"
        ],
        "Startup": [
            "Python", "JavaScript", "Java", "C++", "Go", "Rust", "Swift", "Kotlin",
            "React", "Angular", "Vue.js", "Node.js", "Express.js", "Django", "Flask", "Spring Boot",
            "HTML", "CSS", "Bootstrap", "Tailwind CSS", "Sass", "Less",
            "SQL", "MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch",
            "Git", "GitHub", "GitLab", "Docker", "Kubernetes", "AWS", "Azure", "GCP",
            "Product Management", "Agile", "Scrum", "Kanban", "User Stories", "Wireframing",
            "Digital Marketing", "SEO", "SEM", "Social Media Marketing", "Content Marketing",
            "Data Analysis", "Analytics", "Google Analytics", "Mixpanel", "Amplitude",
            "Sales", "Customer Success", "Business Development", "Partnership Development"
        ],
        "Research": [
            "Python", "R", "MATLAB", "Julia", "C++", "Fortran", "SAS", "SPSS", "Stata",
            "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "Keras", "Scikit-learn",
            "Data Analysis", "Statistical Analysis", "Time Series Analysis", "Survival Analysis",
            "Experimental Design", "A/B Testing", "Hypothesis Testing", "Regression Analysis",
            "Data Visualization", "Matplotlib", "Seaborn", "Plotly", "D3.js", "Tableau",
            "Research Methodology", "Literature Review", "Survey Design", "Interview Techniques",
            "Academic Writing", "LaTeX", "Zotero", "Mendeley", "EndNote", "Reference Management",
            "Grant Writing", "Proposal Writing", "Budget Planning", "Project Management"
        ]
    }
    
    # Generate skills data for each sector
    for sector, skills in sector_skills_mapping.items():
        # Common skills for the sector
        common_skills = ", ".join(random.sample(skills, min(8, len(skills))))
        
        # Typical roles for the sector
        if sector == "Technology":
            typical_roles = "Software Developer, Web Developer, Full Stack Developer, Mobile App Developer, DevOps Engineer, Cloud Engineer, Data Engineer, System Administrator"
        elif sector == "Finance":
            typical_roles = "Financial Analyst, Investment Analyst, Risk Analyst, Credit Analyst, Portfolio Manager, Quantitative Analyst, Financial Advisor, Accountant"
        elif sector == "Healthcare":
            typical_roles = "Healthcare Data Analyst, Clinical Research Coordinator, Health Informatics Specialist, Medical Writer, Healthcare IT Specialist, Biostatistician, Epidemiologist"
        elif sector == "Education":
            typical_roles = "Educational Technology Specialist, Curriculum Developer, Instructional Designer, Learning Experience Designer, Educational Researcher, Academic Coordinator"
        elif sector == "Marketing":
            typical_roles = "Digital Marketing Specialist, Social Media Manager, Content Marketing Manager, SEO Specialist, PPC Specialist, Brand Manager, Marketing Analyst"
        elif sector == "Consulting":
            typical_roles = "Business Analyst, Management Consultant, Strategy Consultant, Operations Consultant, IT Consultant, Financial Consultant, HR Consultant"
        elif sector == "E-commerce":
            typical_roles = "E-commerce Manager, Product Manager, Digital Marketing Specialist, Customer Experience Manager, Supply Chain Analyst, Data Analyst, UX Designer"
        elif sector == "Manufacturing":
            typical_roles = "Manufacturing Engineer, Quality Engineer, Process Engineer, Production Manager, Supply Chain Manager, Industrial Engineer, Operations Manager"
        elif sector == "Media":
            typical_roles = "Content Creator, Social Media Manager, Video Producer, Graphic Designer, Digital Marketing Specialist, Brand Manager, Communications Specialist"
        elif sector == "Non-profit":
            typical_roles = "Program Manager, Grant Writer, Fundraising Coordinator, Volunteer Manager, Communications Specialist, Community Outreach Coordinator, Development Officer"
        elif sector == "Government":
            typical_roles = "Policy Analyst, Program Manager, Research Analyst, Budget Analyst, Compliance Officer, Public Affairs Specialist, Administrative Officer"
        elif sector == "Startup":
            typical_roles = "Product Manager, Business Development Manager, Marketing Manager, Operations Manager, Customer Success Manager, Sales Manager, Growth Hacker"
        else:  # Research
            typical_roles = "Research Analyst, Data Scientist, Research Assistant, Lab Technician, Research Coordinator, Scientific Writer, Research Manager"
        
        # Type of work
        work_types = [
            "Full-time", "Part-time", "Contract", "Freelance", "Internship", "Volunteer",
            "Remote", "On-site", "Hybrid", "Flexible hours", "Project-based"
        ]
        
        skills_data.append({
            "Sector": sector,
            "Common_Skills": common_skills,
            "Typical_Roles": typical_roles,
            "Work_Type": random.choice(work_types)
        })
    
    return pd.DataFrame(skills_data)

def create_updated_market_details():
    """Create updated market details with comprehensive sector information."""
    
    market_data = []
    
    # Sector information with updated demand and trends
    sector_info = {
        "Technology": {
            "avg_stipend": 45000,
            "demand_level": "Very High",
            "growth_trend": "Rapidly Rising",
            "job_growth": 25,
            "competition": "High",
            "remote_friendly": "Very High"
        },
        "Finance": {
            "avg_stipend": 35000,
            "demand_level": "High",
            "growth_trend": "Stable",
            "job_growth": 15,
            "competition": "High",
            "remote_friendly": "Medium"
        },
        "Healthcare": {
            "avg_stipend": 30000,
            "demand_level": "Very High",
            "growth_trend": "Rapidly Rising",
            "job_growth": 30,
            "competition": "Medium",
            "remote_friendly": "Medium"
        },
        "Education": {
            "avg_stipend": 25000,
            "demand_level": "High",
            "growth_trend": "Rising",
            "job_growth": 20,
            "competition": "Medium",
            "remote_friendly": "High"
        },
        "Marketing": {
            "avg_stipend": 28000,
            "demand_level": "High",
            "growth_trend": "Rising",
            "job_growth": 18,
            "competition": "High",
            "remote_friendly": "High"
        },
        "Consulting": {
            "avg_stipend": 40000,
            "demand_level": "High",
            "growth_trend": "Stable",
            "job_growth": 12,
            "competition": "Very High",
            "remote_friendly": "Medium"
        },
        "E-commerce": {
            "avg_stipend": 32000,
            "demand_level": "Very High",
            "growth_trend": "Rapidly Rising",
            "job_growth": 35,
            "competition": "High",
            "remote_friendly": "High"
        },
        "Manufacturing": {
            "avg_stipend": 30000,
            "demand_level": "Medium",
            "growth_trend": "Stable",
            "job_growth": 8,
            "competition": "Medium",
            "remote_friendly": "Low"
        },
        "Media": {
            "avg_stipend": 25000,
            "demand_level": "Medium",
            "growth_trend": "Rising",
            "job_growth": 15,
            "competition": "High",
            "remote_friendly": "High"
        },
        "Non-profit": {
            "avg_stipend": 20000,
            "demand_level": "Medium",
            "growth_trend": "Stable",
            "job_growth": 10,
            "competition": "Medium",
            "remote_friendly": "High"
        },
        "Government": {
            "avg_stipend": 28000,
            "demand_level": "Medium",
            "growth_trend": "Stable",
            "job_growth": 5,
            "competition": "Medium",
            "remote_friendly": "Medium"
        },
        "Startup": {
            "avg_stipend": 35000,
            "demand_level": "High",
            "growth_trend": "Rising",
            "job_growth": 25,
            "competition": "High",
            "remote_friendly": "Very High"
        },
        "Research": {
            "avg_stipend": 38000,
            "demand_level": "High",
            "growth_trend": "Rising",
            "job_growth": 20,
            "competition": "High",
            "remote_friendly": "Medium"
        }
    }
    
    for sector, info in sector_info.items():
        market_data.append({
            "Sector": sector,
            "Avg_Stipend (₹)": info["avg_stipend"],
            "Demand_Level": info["demand_level"],
            "Growth_Trend": info["growth_trend"],
            "Job_Growth_Percentage": info["job_growth"],
            "Competition_Level": info["competition"],
            "Remote_Friendly": info["remote_friendly"]
        })
    
    return pd.DataFrame(market_data)

def create_updated_location_details():
    """Create updated location details with comprehensive location information."""
    
    location_data = []
    
    # Indian cities with their states
    indian_cities = [
        ("Mumbai", "Maharashtra"), ("Delhi", "Delhi"), ("Bangalore", "Karnataka"),
        ("Hyderabad", "Telangana"), ("Chennai", "Tamil Nadu"), ("Kolkata", "West Bengal"),
        ("Pune", "Maharashtra"), ("Ahmedabad", "Gujarat"), ("Jaipur", "Rajasthan"),
        ("Surat", "Gujarat"), ("Lucknow", "Uttar Pradesh"), ("Kanpur", "Uttar Pradesh"),
        ("Nagpur", "Maharashtra"), ("Indore", "Madhya Pradesh"), ("Thane", "Maharashtra"),
        ("Bhopal", "Madhya Pradesh"), ("Visakhapatnam", "Andhra Pradesh"), ("Patna", "Bihar"),
        ("Vadodara", "Gujarat"), ("Ghaziabad", "Uttar Pradesh"), ("Ludhiana", "Punjab"),
        ("Agra", "Uttar Pradesh"), ("Nashik", "Maharashtra"), ("Faridabad", "Haryana"),
        ("Meerut", "Uttar Pradesh"), ("Rajkot", "Gujarat"), ("Varanasi", "Uttar Pradesh"),
        ("Srinagar", "Jammu & Kashmir"), ("Aurangabad", "Maharashtra"), ("Navi Mumbai", "Maharashtra")
    ]
    
    # US cities with their states
    us_cities = [
        ("New York", "New York"), ("San Francisco", "California"), ("Los Angeles", "California"),
        ("Chicago", "Illinois"), ("Boston", "Massachusetts"), ("Seattle", "Washington"),
        ("Austin", "Texas"), ("Denver", "Colorado"), ("Miami", "Florida"),
        ("Atlanta", "Georgia"), ("Dallas", "Texas"), ("Phoenix", "Arizona"),
        ("Philadelphia", "Pennsylvania"), ("Detroit", "Michigan"), ("Minneapolis", "Minnesota"),
        ("Portland", "Oregon"), ("Las Vegas", "Nevada"), ("Nashville", "Tennessee"),
        ("Orlando", "Florida"), ("Tampa", "Florida"), ("Charlotte", "North Carolina"),
        ("Raleigh", "North Carolina"), ("Indianapolis", "Indiana"), ("Columbus", "Ohio"),
        ("Milwaukee", "Wisconsin"), ("Kansas City", "Missouri"), ("Salt Lake City", "Utah"),
        ("Memphis", "Tennessee"), ("Louisville", "Kentucky"), ("Birmingham", "Alabama"),
        ("Richmond", "Virginia"), ("Hartford", "Connecticut"), ("Pittsburgh", "Pennsylvania")
    ]
    
    # Add remote option
    location_data.append({
        "Location_ID": 1,
        "City": "Remote",
        "State/Country": "Global",
        "Remote_Available": "Yes",
        "Work_Type": "Remote",
        "Cost_of_Living": "Variable",
        "Tech_Hub_Score": 8,
        "Internship_Availability": "Very High"
    })
    
    # Add Indian cities
    for i, (city, state) in enumerate(indian_cities, start=2):
        location_data.append({
            "Location_ID": i,
            "City": city,
            "State/Country": state,
            "Remote_Available": "Yes",
            "Work_Type": "Remote",
            "Cost_of_Living": random.choice(["Low", "Medium", "High"]),
            "Tech_Hub_Score": random.randint(6, 10),
            "Internship_Availability": random.choice(["High", "Very High"])
        })
    
    # Add US cities
    for i, (city, state) in enumerate(us_cities, start=len(indian_cities) + 2):
        location_data.append({
            "Location_ID": i,
            "City": city,
            "State/Country": state,
            "Remote_Available": "Yes",
            "Work_Type": "On-site",
            "Cost_of_Living": random.choice(["Medium", "High", "Very High"]),
            "Tech_Hub_Score": random.randint(7, 10),
            "Internship_Availability": random.choice(["Medium", "High", "Very High"])
        })
    
    return pd.DataFrame(location_data)

def main():
    """Main function to update all datasets."""
    
    print("🔄 Updating all datasets for the Internship Recommendation Engine...")
    print("=" * 60)
    
    # Create updated datasets
    print("📊 Creating updated Candidate Details...")
    candidates_df = create_updated_candidate_details()
    candidates_df.to_excel("data/Candidate_Details.xlsx", index=False)
    print(f"✅ Created {len(candidates_df)} candidate records")
    
    print("\n📊 Creating updated Internship Details...")
    internships_df = create_updated_internship_details()
    internships_df.to_excel("data/Internship_Details.xlsx", index=False)
    print(f"✅ Created {len(internships_df)} internship records")
    
    print("\n📊 Creating updated Skills Details...")
    skills_df = create_updated_skills_details()
    skills_df.to_excel("data/Skills_Details.xlsx", index=False)
    print(f"✅ Created {len(skills_df)} skill sector records")
    
    print("\n📊 Creating updated Market Details...")
    market_df = create_updated_market_details()
    market_df.to_excel("data/Market_Details.xlsx", index=False)
    print(f"✅ Created {len(market_df)} market sector records")
    
    print("\n📊 Creating updated Location Details...")
    location_df = create_updated_location_details()
    location_df.to_excel("data/Location_Details.xlsx", index=False)
    print(f"✅ Created {len(location_df)} location records")
    
    print("\n" + "=" * 60)
    print("🎉 All datasets have been successfully updated!")
    print("\n📈 Dataset Summary:")
    print(f"   • Candidates: {len(candidates_df)} records")
    print(f"   • Internships: {len(internships_df)} records")
    print(f"   • Skills: {len(skills_df)} sector mappings")
    print(f"   • Market: {len(market_df)} sector analyses")
    print(f"   • Locations: {len(location_df)} location options")
    
    print("\n🔧 Key Updates:")
    print("   • Added comprehensive Indian cities for remote work")
    print("   • Added US cities for on-site work")
    print("   • Enhanced skills mapping for all sectors")
    print("   • Updated market demand and growth trends")
    print("   • Added hybrid work options")
    print("   • Improved location categorization")
    
    print("\n✨ The system is now ready with updated datasets!")

if __name__ == "__main__":
    main()
