# ai_utils.py
import re

def extract_technologies(resume_text: str) -> dict:
    """
    Extract technologies from resume text
    Returns dict with categories: frontend, backend, database, languages, tools
    """
    text_lower = resume_text.lower()
    
    tech_stack = {
        'frontend': [],
        'backend': [],
        'database': [],
        'languages': [],
        'cloud': [],
        'tools': []
    }
    
    # Frontend technologies
    frontend_tech = {
        'react': 'React.js', 'reactjs': 'React.js', 'react.js': 'React.js',
        'next': 'Next.js', 'nextjs': 'Next.js', 'next.js': 'Next.js',
        'vue': 'Vue.js', 'angular': 'Angular',
        'html': 'HTML5', 'css': 'CSS3', 'tailwind': 'Tailwind CSS',
        'bootstrap': 'Bootstrap', 'material': 'Material UI',
        'redux': 'Redux', 'typescript': 'TypeScript'
    }
    
    # Backend technologies
    backend_tech = {
        'node': 'Node.js', 'nodejs': 'Node.js', 'express': 'Express.js',
        'fastapi': 'FastAPI', 'django': 'Django', 'flask': 'Flask',
        'spring': 'Spring Boot', 'laravel': 'Laravel', '.net': '.NET',
        'graphql': 'GraphQL', 'rest': 'REST APIs', 'api': 'API Development'
    }
    
    # Databases
    database_tech = {
        'mongodb': 'MongoDB', 'mysql': 'MySQL', 'postgresql': 'PostgreSQL',
        'postgres': 'PostgreSQL', 'sql': 'SQL', 'nosql': 'NoSQL',
        'redis': 'Redis', 'firebase': 'Firebase'
    }
    
    # Programming Languages
    languages = {
        'javascript': 'JavaScript', 'python': 'Python', 'java': 'Java',
        'c++': 'C++', 'cpp': 'C++', 'go': 'Go', 'rust': 'Rust',
        'php': 'PHP', 'ruby': 'Ruby', 'c#': 'C#'
    }
    
    # Cloud & DevOps
    cloud_tools = {
        'aws': 'AWS', 'azure': 'Azure', 'gcp': 'Google Cloud',
        'docker': 'Docker', 'kubernetes': 'Kubernetes', 'jenkins': 'Jenkins',
        'git': 'Git', 'github': 'GitHub', 'gitlab': 'GitLab'
    }
    
    # Development Tools
    dev_tools = {
        'vscode': 'VS Code', 'postman': 'Postman', 'figma': 'Figma',
        'jira': 'Jira', 'agile': 'Agile', 'scrum': 'Scrum'
    }
    
    # Extract technologies
    for key, value in frontend_tech.items():
        if key in text_lower and value not in tech_stack['frontend']:
            tech_stack['frontend'].append(value)
    
    for key, value in backend_tech.items():
        if key in text_lower and value not in tech_stack['backend']:
            tech_stack['backend'].append(value)
    
    for key, value in database_tech.items():
        if key in text_lower and value not in tech_stack['database']:
            tech_stack['database'].append(value)
    
    for key, value in languages.items():
        if key in text_lower and value not in tech_stack['languages']:
            tech_stack['languages'].append(value)
    
    for key, value in cloud_tools.items():
        if key in text_lower and value not in tech_stack['cloud']:
            tech_stack['cloud'].append(value)
    
    for key, value in dev_tools.items():
        if key in text_lower and value not in tech_stack['tools']:
            tech_stack['tools'].append(value)
    
    return tech_stack


def determine_profile(tech_stack: dict) -> str:
    """
    Determine the career profile based on tech stack
    """
    has_frontend = len(tech_stack['frontend']) > 0
    has_backend = len(tech_stack['backend']) > 0
    has_python = 'Python' in tech_stack['languages']
    has_js = 'JavaScript' in tech_stack['languages']
    has_java = 'Java' in tech_stack['languages']
    
    if has_frontend and has_backend:
        return "Full Stack Developer"
    elif has_frontend and not has_backend:
        return "Frontend Developer"
    elif has_backend and not has_frontend:
        return "Backend Developer"
    elif has_python and 'Django' not in tech_stack['backend'] and 'Flask' not in tech_stack['backend']:
        return "Python Developer"
    elif has_java:
        return "Java Developer"
    else:
        return "Software Developer"


def get_career_roadmap(profile: str, tech_stack: dict) -> str:
    """
    Generate career roadmap based on profile
    """
    roadmaps = {
        "Full Stack Developer": """Career Roadmap:
Step 1 (0-3 months): Strengthen your full-stack fundamentals by building 2-3 complete projects (frontend + backend + database) and deploy them live. Focus on writing clean, maintainable code and understanding the entire request-response cycle.

Step 2 (3-9 months): Learn advanced concepts like state management (Redux/Context API), authentication (JWT, OAuth), API optimization, and database indexing. Start contributing to open-source projects and participate in hackathons to gain real-world experience.

Step 3 (9-18 months): Master system design basics, learn containerization (Docker), explore cloud deployment (AWS/Azure), and work toward a junior full-stack developer role. Build a portfolio showcasing scalable applications with proper architecture.""",

        "Frontend Developer": """Career Roadmap:
Step 1 (0-3 months): Master JavaScript fundamentals, ES6+ features, and build responsive, pixel-perfect UIs. Create 3-4 polished projects focusing on user experience, accessibility, and performance optimization.

Step 2 (3-9 months): Learn advanced React patterns (hooks, context, custom hooks), TypeScript for type safety, and state management libraries. Practice component design, implement animations, and learn testing frameworks like Jest.

Step 3 (9-18 months): Explore Next.js for SSR/SSG, learn Progressive Web Apps (PWA), Web Vitals optimization, and modern build tools. Build a strong portfolio and target junior frontend developer positions at product companies.""",

        "Backend Developer": """Career Roadmap:
Step 1 (0-3 months): Master RESTful API design, authentication/authorization, database operations, and error handling. Build 3-4 backend projects with proper folder structure, validation, and documentation.

Step 2 (3-9 months): Learn advanced database concepts (indexing, query optimization, transactions), caching strategies (Redis), message queues, and API security best practices. Understand microservices architecture basics.

Step 3 (9-18 months): Dive into system design fundamentals, learn Docker, explore cloud services (AWS Lambda, EC2, RDS), and implement CI/CD pipelines. Apply for junior backend developer roles at startups and tech companies.""",

        "Python Developer": """Career Roadmap:
Step 1 (0-3 months): Strengthen Python fundamentals, learn OOP concepts, and build projects in your area of interest (web scraping, automation, data processing, or backend APIs). Focus on writing Pythonic code.

Step 2 (3-9 months): Specialize in a domain: Web Development (Django/FastAPI), Data Analysis (Pandas, NumPy), or Automation. Learn testing (pytest), virtual environments, and package management. Contribute to open-source Python projects.

Step 3 (9-18 months): Depending on your specialization, learn deployment (Heroku, AWS), databases (PostgreSQL/MongoDB), or data visualization tools. Build a portfolio of well-documented projects and apply for entry-level Python developer positions.""",

        "Software Developer": """Career Roadmap:
Step 1 (0-3 months): Choose a specialization (Web, Mobile, or Backend) and focus on mastering one language and framework. Build 3-4 projects demonstrating problem-solving skills and clean code practices.

Step 2 (3-9 months): Learn data structures & algorithms, practice on LeetCode/HackerRank, understand Git workflows, and participate in coding challenges. Build projects that solve real-world problems.

Step 3 (9-18 months): Learn testing, debugging, and deployment practices. Understand software development lifecycle, agile methodologies, and collaborate on team projects or open-source contributions. Apply for junior developer internships and full-time roles."""
    }
    
    return roadmaps.get(profile, roadmaps["Software Developer"])


def get_skills_to_learn(profile: str, tech_stack: dict) -> str:
    """
    Suggest skills to learn based on current profile and tech stack
    """
    has_typescript = 'TypeScript' in tech_stack['frontend']
    has_docker = 'Docker' in tech_stack['cloud']
    has_react = 'React.js' in tech_stack['frontend']
    has_node = 'Node.js' in tech_stack['backend']
    has_git = 'Git' in tech_stack['cloud']
    
    skills_map = {
        "Full Stack Developer": f"""Skills to Learn Next:
- TypeScript: Add type safety to your JavaScript/React code for better maintainability and fewer bugs{'✓ (Already learning!)' if has_typescript else ''}
- Docker & Docker Compose: Learn containerization to ensure your apps run consistently across different environments{'✓' if has_docker else ''}
- Testing Frameworks: Learn Jest for frontend and Pytest/Mocha for backend to write automated tests
- CI/CD Basics: Understand GitHub Actions or Jenkins for automated deployment pipelines
- System Design Fundamentals: Learn how to design scalable systems (load balancing, caching, database sharding)""",

        "Frontend Developer": f"""Skills to Learn Next:
- TypeScript: Essential for modern React development - adds type checking and better IDE support{'✓' if has_typescript else ''}
- Next.js: Learn server-side rendering (SSR) and static site generation (SSG) for better SEO and performance
- Testing: Master Jest and React Testing Library for component testing
- State Management: Deep dive into Redux Toolkit or Zustand for complex state management
- Performance Optimization: Learn code splitting, lazy loading, Web Vitals, and Lighthouse optimization""",

        "Backend Developer": f"""Skills to Learn Next:
- Docker: Essential for modern backend development - containerize your applications{'✓' if has_docker else ''}
- Redis: Learn caching strategies to improve API performance and reduce database load
- Message Queues: Understand RabbitMQ or AWS SQS for handling asynchronous tasks
- API Security: Master JWT, OAuth 2.0, rate limiting, and input validation techniques
- Database Optimization: Learn indexing, query optimization, and database connection pooling""",

        "Python Developer": f"""Skills to Learn Next:
- FastAPI: Modern, fast Python framework for building APIs with automatic documentation
- Docker: Containerize your Python applications for easy deployment{'✓' if has_docker else ''}
- Pytest: Write comprehensive unit tests and integration tests for your Python code
- PostgreSQL: Learn advanced SQL queries, transactions, and database design patterns
- Celery: Implement background task processing for time-consuming operations""",

        "Software Developer": f"""Skills to Learn Next:
- Git & GitHub: Master version control, branching strategies, and collaboration workflows{'✓' if has_git else ''}
- Data Structures & Algorithms: Practice on LeetCode/HackerRank - essential for technical interviews
- RESTful API Design: Learn how to design and consume APIs following REST principles
- Database Fundamentals: Understand SQL queries, relationships, normalization, and basic optimization
- Testing Basics: Learn to write unit tests and understand test-driven development (TDD)"""
    }
    
    return skills_map.get(profile, skills_map["Software Developer"])


def get_future_roles(profile: str, tech_stack: dict) -> str:
    """
    Suggest future job roles based on profile
    """
    roles_map = {
        "Full Stack Developer": """Future Job Roles:
- Junior Full Stack Developer: Work on both frontend and backend features in a collaborative team environment (Expected salary: ₹4-6 LPA)
- MERN/MEAN Stack Developer: Specialize in popular JavaScript stacks for startups and product companies (Expected salary: ₹5-7 LPA)
- Full Stack Engineer (Product Teams): Join product-based companies to build and scale user-facing applications (Expected salary: ₹6-9 LPA)""",

        "Frontend Developer": """Future Job Roles:
- Junior Frontend Developer: Build responsive user interfaces and collaborate with design teams (Expected salary: ₹3.5-5.5 LPA)
- React Developer: Specialize in React.js development for modern web applications (Expected salary: ₹4-6 LPA)
- UI Developer: Focus on creating pixel-perfect, accessible, and performant user interfaces (Expected salary: ₹4.5-6.5 LPA)""",

        "Backend Developer": """Future Job Roles:
- Junior Backend Developer: Build and maintain server-side logic, APIs, and database operations (Expected salary: ₹4-6 LPA)
- API Developer: Specialize in designing and building RESTful/GraphQL APIs for applications (Expected salary: ₹4.5-6.5 LPA)
- Backend Engineer (Microservices): Work on distributed systems and scalable backend architecture (Expected salary: ₹5-8 LPA)""",

        "Python Developer": """Future Job Roles:
- Junior Python Developer: Work on backend services, automation, or data processing tasks (Expected salary: ₹3.5-5.5 LPA)
- Django/FastAPI Developer: Build web applications and APIs using Python frameworks (Expected salary: ₹4-6 LPA)
- Python Backend Engineer: Develop scalable backend systems for web applications (Expected salary: ₹4.5-7 LPA)""",

        "Software Developer": """Future Job Roles:
- Junior Software Developer: Write code, fix bugs, and learn from senior developers in a team (Expected salary: ₹3.5-5 LPA)
- Associate Software Engineer: Contribute to feature development and participate in code reviews (Expected salary: ₹4-6 LPA)
- Software Development Engineer (SDE-1): Work on product features, testing, and deployment at tech companies (Expected salary: ₹5-8 LPA)"""
    }
    
    return roles_map.get(profile, roles_map["Software Developer"])


def suggest_goals_from_resume(resume_text: str) -> str:
    """
    Main function to generate career suggestions from resume
    No AI needed - pure rule-based logic
    """
    try:
        # Extract technologies from resume
        tech_stack = extract_technologies(resume_text)
        
        # Determine career profile
        profile = determine_profile(tech_stack)
        
        # Generate suggestions
        roadmap = get_career_roadmap(profile, tech_stack)
        skills = get_skills_to_learn(profile, tech_stack)
        roles = get_future_roles(profile, tech_stack)
        
        # Combine all sections
        result = f"""{roadmap}

{skills}

{roles}

---
Profile Detected: {profile}
Tech Stack: {', '.join(tech_stack['frontend'] + tech_stack['backend'] + tech_stack['languages'][:3]) or 'General Developer'}"""
        
        return result
        
    except Exception as e:
        return f"Error generating suggestions: {str(e)}"