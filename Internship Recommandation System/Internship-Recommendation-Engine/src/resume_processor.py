"""
Resume processing module for extracting skills from uploaded resumes.
Supports PDF, DOC, and DOCX formats.
"""

import os
import re
import tempfile
from typing import List, Set, Optional
from pathlib import Path

try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

try:
    import docx2txt
    DOCX2TXT_AVAILABLE = True
except ImportError:
    DOCX2TXT_AVAILABLE = False

try:
    import python_docx
    PYTHON_DOCX_AVAILABLE = True
except ImportError:
    PYTHON_DOCX_AVAILABLE = False


class ResumeProcessor:
    """Process resumes to extract skills and other relevant information."""
    
    def __init__(self):
        self.skill_keywords = {
            # Programming Languages
            'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust',
            'swift', 'kotlin', 'scala', 'r', 'matlab', 'perl', 'shell', 'bash', 'powershell',
            
            # Web Technologies
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django', 'flask',
            'spring', 'laravel', 'symfony', 'rails', 'jquery', 'bootstrap', 'sass', 'less',
            'webpack', 'gulp', 'grunt', 'npm', 'yarn',
            
            # Databases
            'sql', 'mysql', 'postgresql', 'oracle', 'sqlite', 'mongodb', 'redis', 'cassandra',
            'elasticsearch', 'dynamodb', 'neo4j', 'firebase',
            
            # Cloud & DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'gitlab', 'github',
            'terraform', 'ansible', 'chef', 'puppet', 'ci/cd', 'devops',
            
            # Data Science & ML
            'machine learning', 'deep learning', 'artificial intelligence', 'data science',
            'pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch', 'keras', 'opencv',
            'matplotlib', 'seaborn', 'plotly', 'jupyter', 'spark', 'hadoop',
            
            # Mobile Development
            'android', 'ios', 'react native', 'flutter', 'xamarin', 'ionic', 'cordova',
            
            # Other Technologies
            'git', 'svn', 'mercurial', 'linux', 'unix', 'windows', 'macos',
            'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'kanban',
            'jira', 'confluence', 'slack', 'trello', 'asana'
        }
        
        # Common skill variations and synonyms
        self.skill_synonyms = {
            'js': 'javascript',
            'node': 'node.js',
            'reactjs': 'react',
            'vuejs': 'vue',
            'angularjs': 'angular',
            'ml': 'machine learning',
            'ai': 'artificial intelligence',
            'ds': 'data science',
            'db': 'database',
            'ui': 'user interface',
            'ux': 'user experience',
            'api': 'rest api',
            'aws': 'amazon web services',
            'gcp': 'google cloud platform',
            'azure': 'microsoft azure'
        }
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file."""
        if not PDF_AVAILABLE:
            raise ImportError("PyPDF2 is required for PDF processing. Install with: pip install PyPDF2")
        
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return ""
        
        return text
    
    def extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file."""
        text = ""
        
        # Try different methods for DOCX processing
        if DOCX_AVAILABLE:
            try:
                doc = Document(file_path)
                for paragraph in doc.paragraphs:
                    text += paragraph.text + "\n"
            except Exception as e:
                print(f"Error with python-docx: {e}")
        
        if not text and DOCX2TXT_AVAILABLE:
            try:
                text = docx2txt.process(file_path)
            except Exception as e:
                print(f"Error with docx2txt: {e}")
        
        return text
    
    def extract_text_from_doc(self, file_path: str) -> str:
        """Extract text from DOC file (limited support)."""
        # For DOC files, we'll try to use docx2txt as it sometimes works
        if DOCX2TXT_AVAILABLE:
            try:
                return docx2txt.process(file_path)
            except Exception as e:
                print(f"Error reading DOC file: {e}")
        return ""
    
    def extract_text(self, file_path: str) -> str:
        """Extract text from resume file based on file extension."""
        file_ext = Path(file_path).suffix.lower()
        
        if file_ext == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif file_ext == '.docx':
            return self.extract_text_from_docx(file_path)
        elif file_ext == '.doc':
            return self.extract_text_from_doc(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_ext}")
    
    def normalize_skill(self, skill: str) -> str:
        """Normalize skill name for better matching."""
        skill = skill.lower().strip()
        
        # Remove common prefixes/suffixes
        skill = re.sub(r'^(proficient in|experienced with|skilled in|knowledge of|expert in)\s+', '', skill)
        skill = re.sub(r'\s+(programming|development|coding|language|framework|tool|technology)$', '', skill)
        
        # Handle synonyms
        if skill in self.skill_synonyms:
            skill = self.skill_synonyms[skill]
        
        return skill
    
    def extract_skills_from_text(self, text: str) -> Set[str]:
        """Extract skills from resume text."""
        if not text:
            return set()
        
        # Convert to lowercase for matching
        text_lower = text.lower()
        
        found_skills = set()
        
        # Look for exact matches
        for skill in self.skill_keywords:
            if skill in text_lower:
                found_skills.add(skill)
        
        # Look for skills mentioned with common patterns
        skill_patterns = [
            r'(?:proficient in|experienced with|skilled in|knowledge of|expert in)\s+([a-zA-Z\s]+?)(?:\s|,|\.|$)',
            r'(?:technologies?|skills?|tools?|languages?|frameworks?):\s*([a-zA-Z\s,]+)',
            r'(?:programming languages?|technologies?|tools?):\s*([a-zA-Z\s,]+)',
        ]
        
        for pattern in skill_patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            for match in matches:
                # Split by common separators
                skills = re.split(r'[,;|/\n]', match)
                for skill in skills:
                    skill = self.normalize_skill(skill)
                    if skill and len(skill) > 2:  # Avoid very short matches
                        found_skills.add(skill)
        
        # Look for skills in bullet points or lists
        bullet_points = re.findall(r'[•\-\*]\s*([^•\-\*\n]+)', text_lower)
        for point in bullet_points:
            for skill in self.skill_keywords:
                if skill in point:
                    found_skills.add(skill)
        
        return found_skills
    
    def process_resume(self, file_path: str) -> dict:
        """Process resume file and extract skills and other information."""
        try:
            # Extract text
            text = self.extract_text(file_path)
            
            if not text:
                return {
                    'success': False,
                    'error': 'Could not extract text from resume',
                    'skills': set(),
                    'text': ''
                }
            
            # Extract skills
            skills = self.extract_skills_from_text(text)
            
            # Extract other information
            info = {
                'success': True,
                'skills': skills,
                'text': text,
                'word_count': len(text.split()),
                'char_count': len(text)
            }
            
            return info
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'skills': set(),
                'text': ''
            }
    
    def get_skill_suggestions(self, extracted_skills: Set[str]) -> List[str]:
        """Get skill suggestions based on extracted skills."""
        suggestions = []
        
        # Map extracted skills to common skill names
        skill_mapping = {
            'python': 'Python',
            'javascript': 'JavaScript',
            'java': 'Java',
            'react': 'React',
            'node.js': 'Node.js',
            'sql': 'SQL',
            'html': 'HTML',
            'css': 'CSS',
            'machine learning': 'Machine Learning',
            'data analysis': 'Data Analysis',
            'aws': 'AWS',
            'docker': 'Docker',
            'git': 'Git',
            'mongodb': 'MongoDB',
            'express': 'Express.js',
            'django': 'Django',
            'flask': 'Flask',
            'tensorflow': 'TensorFlow',
            'pandas': 'Pandas',
            'numpy': 'NumPy'
        }
        
        for skill in extracted_skills:
            if skill in skill_mapping:
                suggestions.append(skill_mapping[skill])
        
        return suggestions


def process_resume_file(file_path: str) -> dict:
    """Convenience function to process a resume file."""
    processor = ResumeProcessor()
    return processor.process_resume(file_path)


def get_skill_suggestions_from_resume(file_path: str) -> List[str]:
    """Get skill suggestions from a resume file."""
    processor = ResumeProcessor()
    result = processor.process_resume(file_path)
    
    if result['success']:
        return processor.get_skill_suggestions(result['skills'])
    else:
        return []
