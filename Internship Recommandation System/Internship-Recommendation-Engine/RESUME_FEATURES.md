# Resume Upload and Skill Matching Features

## Overview
The Internship Recommendation Engine now includes advanced resume processing capabilities that automatically extract skills from uploaded resumes and match them with available internships.

## New Features

### 1. Enhanced Login/Registration Page
- **Comprehensive Form**: Name, email, password, skills selection, and sector preference
- **Skills Selection**: Interactive grid with 20+ popular technical skills
- **Resume Upload**: Drag-and-drop interface supporting PDF, DOC, and DOCX files
- **Real-time Validation**: Client-side validation for file types and form completeness

### 2. Resume Processing
- **Multi-format Support**: PDF, DOC, and DOCX files
- **Skill Extraction**: Automatic extraction of technical skills from resume text
- **Smart Matching**: Combines manually selected skills with resume-extracted skills
- **Error Handling**: Graceful handling of unsupported files or processing errors

### 3. Improved Recommendations
- **Top 5 Results**: Shows only the top 5 most relevant internships
- **Skill-based Matching**: Uses both manual and resume-extracted skills
- **Enhanced Scoring**: Better matching algorithm considering all skill sources

## Technical Implementation

### Resume Processing Module (`resume_processor.py`)
- **PyPDF2**: For PDF text extraction
- **python-docx**: For DOCX file processing
- **docx2txt**: Fallback for DOC/DOCX processing
- **Skill Recognition**: Pattern matching for 50+ technical skills
- **Text Normalization**: Cleans and standardizes extracted text

### Updated Routes
- **`/login`**: New comprehensive registration/login page
- **`/login-existing`**: Simple login for existing users
- **`/recommendations`**: Updated to show top 5 results

### Dependencies Added
```
PyPDF2==3.0.1
python-docx==1.1.0
docx2txt==0.8
```

## Installation

1. **Install Dependencies**:
   ```bash
   python install_resume_deps.py
   ```
   Or manually:
   ```bash
   pip install PyPDF2==3.0.1 python-docx==1.1.0 docx2txt==0.8
   ```

2. **Run the Application**:
   ```bash
   python run.py
   ```

## Usage

### For New Users
1. Visit the main page (`/`)
2. Fill out the comprehensive form:
   - Enter name, email, and password
   - Select your skills from the interactive grid
   - Choose your preferred sector
   - Upload your resume (optional but recommended)
3. Click "Get My Internship Recommendations"
4. View your top 5 personalized internship recommendations

### For Existing Users
1. Click "Login here" on the main page
2. Enter your email and password
3. Access your personalized recommendations

## Supported Skills

The system recognizes 50+ technical skills including:
- **Programming Languages**: Python, JavaScript, Java, C++, etc.
- **Web Technologies**: React, Angular, Vue, Node.js, etc.
- **Databases**: SQL, MongoDB, PostgreSQL, etc.
- **Cloud & DevOps**: AWS, Azure, Docker, Kubernetes, etc.
- **Data Science**: Machine Learning, Pandas, NumPy, etc.
- **Mobile Development**: Android, iOS, React Native, etc.

## File Upload Limits
- **Supported Formats**: PDF, DOC, DOCX
- **Maximum Size**: 5MB
- **Processing**: Automatic skill extraction and matching

## Error Handling
- Invalid file formats are rejected with clear error messages
- Processing errors are logged and handled gracefully
- Users can still proceed without resume upload
- Fallback to manual skill selection if resume processing fails

## Future Enhancements
- Support for more file formats (RTF, TXT)
- Advanced NLP for better skill extraction
- Resume parsing for experience and education
- Integration with job boards and APIs
- Machine learning-based skill matching improvements
