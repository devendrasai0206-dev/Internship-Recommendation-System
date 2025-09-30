# 📚 Internship Recommendation Engine - Code Documentation

## 🔧 **Python Extensions & Libraries Used**

### **Core Framework**
- **Flask** (`flask`) - Web framework for Python
  - `Flask` - Main application class
  - `redirect` - URL redirection
  - `render_template` - Template rendering
  - `request` - HTTP request handling
  - `session` - Session management
  - `url_for` - URL generation

### **Data Processing**
- **pandas** (`pandas`) - Data manipulation and analysis
  - `pd.DataFrame` - Data structure for tabular data
  - `pd.read_excel()` - Excel file reading
  - `pd.concat()` - DataFrame concatenation
  - `pd.isna()` - Null value checking
  - `pd.to_numeric()` - Numeric conversion

### **File Processing**
- **openpyxl** (`openpyxl`) - Excel file handling
- **PyPDF2** (`PyPDF2`) - PDF text extraction
- **python-docx** (`docx`) - DOCX file processing
- **docx2txt** (`docx2txt`) - Alternative DOCX text extraction

### **System & Utilities**
- **os** - Operating system interface
- **uuid** - UUID generation
- **tempfile** - Temporary file handling
- **pathlib** (`Path`) - Path manipulation
- **typing** - Type hints
- **dataclasses** (`@dataclass`) - Data class decorator
- **re** - Regular expressions

---

## 🏗️ **Main Application Functions (`main.py`)**

### **Application Factory**
```python
def create_app() -> Flask:
```
- **Purpose**: Creates and configures the Flask application
- **Returns**: Configured Flask app instance
- **Key Operations**:
  - Loads datasets using `load_all_data()`
  - Preprocesses data using `preprocess_data()`
  - Initializes AuthService
  - Defines all routes

### **Helper Functions**
```python
def get_updated_prepared_data():
```
- **Purpose**: Gets prepared data with updated candidates from auth service
- **Returns**: Dictionary with updated prepared data
- **Usage**: Ensures data consistency across the application

---

## 🛣️ **Route Handlers**

### **1. Home Route**
```python
@app.route("/")
def home():
```
- **Purpose**: Root route that redirects to login
- **Returns**: Redirect to login page
- **Method**: GET only

### **2. Dashboard Route**
```python
@app.route("/dashboard")
def dashboard():
```
- **Purpose**: Main dashboard for authenticated users
- **Returns**: Renders index.html or redirects to questionnaire
- **Authentication**: Required
- **Logic**: Checks if user completed questionnaire

### **3. Login Route**
```python
@app.route("/login", methods=["GET", "POST"])
def login():
```
- **Purpose**: Handles both user registration and login
- **Methods**: GET, POST
- **Features**:
  - Form validation
  - Email format validation
  - Password strength validation
  - Resume upload processing
  - User registration
  - Session management

### **4. Login Existing Route**
```python
@app.route("/login-existing", methods=["GET", "POST"])
def login_existing():
```
- **Purpose**: Simple login for existing users
- **Methods**: GET, POST
- **Features**:
  - Email/password authentication
  - Session creation
  - Error handling

### **5. Questionnaire Route**
```python
@app.route("/questionnaire", methods=["GET", "POST"])
def questionnaire():
```
- **Purpose**: Handles user profile completion
- **Methods**: GET, POST
- **Features**:
  - Skills selection
  - Sector interest selection
  - Location preference
  - Multiple update approaches (by ID, email, fallback)

### **6. Settings Route**
```python
@app.route("/settings", methods=["GET", "POST"])
def settings():
```
- **Purpose**: User profile management
- **Methods**: GET, POST
- **Features**:
  - Profile information update
  - Password change
  - Skills and preferences update
  - Email validation

### **7. Logout Route**
```python
@app.route("/logout")
def logout():
```
- **Purpose**: User logout
- **Returns**: Redirect to login page
- **Action**: Clears session

### **8. Recommendations Route**
```python
@app.route("/recommendations")
def recommendations():
```
- **Purpose**: Displays personalized internship recommendations
- **Authentication**: Required
- **Features**:
  - Calls recommendation engine
  - Location filtering
  - Data conversion for template
  - Score formatting

---

## 🔐 **Authentication Service (`auth.py`)**

### **Data Classes**
```python
@dataclass
class User:
    id: str
    email: str
    name: Optional[str] = None
```
- **Purpose**: User data structure
- **Fields**: ID, email, optional name

### **AuthService Class**

#### **Initialization**
```python
def __init__(self, candidates_df: Optional[pd.DataFrame] = None):
```
- **Purpose**: Initialize authentication service
- **Parameters**: Optional candidates DataFrame
- **Action**: Loads candidates data

#### **Authentication Methods**
```python
def authenticate(self, email: str, password: str) -> Optional[User]:
```
- **Purpose**: Authenticate user credentials
- **Parameters**: Email and password
- **Returns**: User object or None
- **Logic**: Email normalization and password comparison

```python
def register(self, email: str, password: str, name: str, skills: str = "", sector_interest: str = "", location_pref: str = "") -> Optional[User]:
```
- **Purpose**: Register new user
- **Parameters**: User details
- **Returns**: User object or None
- **Features**:
  - Duplicate email check
  - UUID generation
  - DataFrame update
  - Skills list creation

#### **User Management Methods**
```python
def get_user_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
```
- **Purpose**: Retrieve user by ID
- **Returns**: User data dictionary or None
- **Error Handling**: Exception catching and logging

```python
def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
```
- **Purpose**: Retrieve user by email
- **Returns**: User data dictionary or None

#### **Validation Methods**
```python
def validate_email(self, email: str) -> bool:
```
- **Purpose**: Validate email format using regex
- **Returns**: Boolean validation result

```python
def verify_password(self, password: str, hashed_password: str) -> bool:
```
- **Purpose**: Verify password (simple string comparison)
- **Returns**: Boolean verification result

```python
def hash_password(self, password: str) -> str:
```
- **Purpose**: Hash password for storage
- **Returns**: Hashed password (currently returns as-is)

#### **Profile Update Methods**
```python
def update_user_profile(self, user_id: str, skills: str = "", sector_interest: str = "", location_pref: str = "") -> bool:
```
- **Purpose**: Update user profile with questionnaire data
- **Features**:
  - Multiple ID matching approaches
  - Skills list update
  - Debug logging
  - Error handling

```python
def update_user_profile_complete(self, user_id: str, name: str = "", email: str = "", skills: str = "", sector_interest: str = "", location_pref: str = "", new_password: Optional[str] = None) -> bool:
```
- **Purpose**: Complete profile update including personal info and password
- **Features**:
  - Comprehensive field updates
  - Password hashing
  - Detailed logging

---

## 🛠️ **Utility Functions (`utils.py`)**

### **Data Loading Functions**
```python
def resolve_data_dir() -> Path:
```
- **Purpose**: Resolve data directory with multiple fallbacks
- **Fallbacks**:
  1. DATA_DIR environment variable
  2. project/data
  3. project/datafile
  4. CWD/data
  5. CWD/datafile
- **Returns**: Path object

```python
def get_data_paths() -> Dict[str, Path]:
```
- **Purpose**: Get resolved paths for all Excel files
- **Returns**: Dictionary mapping file types to paths
- **Features**: Case-insensitive file matching

```python
def load_excel(path: Path) -> pd.DataFrame:
```
- **Purpose**: Load Excel file with error handling
- **Parameters**: Path to Excel file
- **Returns**: DataFrame
- **Features**: Multiple engine fallbacks

```python
def load_all_data() -> Dict[str, pd.DataFrame]:
```
- **Purpose**: Load all datasets as DataFrames
- **Returns**: Dictionary of DataFrames
- **Features**: Optional education dataset creation

### **Data Processing Functions**
```python
def normalize_text(value: Optional[str]) -> str:
```
- **Purpose**: Normalize text values
- **Returns**: Lowercase, stripped string
- **Handles**: Null values, whitespace

```python
def split_list(value: Optional[str]) -> List[str]:
```
- **Purpose**: Split comma/semicolon-separated strings
- **Returns**: List of normalized tokens
- **Separators**: Comma, semicolon, pipe, slash

```python
def ensure_columns(df: pd.DataFrame, required: List[str], name: str) -> None:
```
- **Purpose**: Validate required columns exist
- **Raises**: ValueError if columns missing

### **Data Preprocessing**
```python
def preprocess_data(candidates: pd.DataFrame, internships: pd.DataFrame, skills: pd.DataFrame, market: pd.DataFrame, education: pd.DataFrame) -> Dict[str, pd.DataFrame]:
```
- **Purpose**: Comprehensive data normalization
- **Features**:
  - Column renaming with aliases
  - Default value creation
  - Skills list normalization
  - Sector normalization
  - Demand score conversion
  - Education indexing

### **Similarity Functions**
```python
def cosine_similarity(set_a: List[str], set_b: List[str]) -> float:
```
- **Purpose**: Calculate cosine-like similarity using Jaccard
- **Formula**: |A ∩ B| / sqrt(|A| * |B|)
- **Returns**: Similarity score (0-1)

```python
def jaccard_similarity(set_a: List[str], set_b: List[str]) -> float:
```
- **Purpose**: Calculate Jaccard similarity
- **Formula**: |A ∩ B| / |A ∪ B|
- **Returns**: Similarity score (0-1)

### **Utility Functions**
```python
def safe_int(value, default: int = 0) -> int:
```
- **Purpose**: Safe integer conversion
- **Returns**: Integer or default value

---

## 🎯 **Recommendation Engine (`recommender.py`)**

### **Data Classes**
```python
@dataclass
class Recommendation:
    internship_id: str
    title: str
    company: Optional[str]
    sector: Optional[str]
    location: Optional[str]
    score: float
    reasons: List[str]
    required_skills: List[str]
    stipend: Optional[float]
    duration: Optional[str]
    description: Optional[str]
```
- **Purpose**: Structured recommendation data
- **Fields**: Complete internship information with scoring

### **Core Functions**
```python
def build_sector_to_demand(market: pd.DataFrame) -> Dict[str, float]:
```
- **Purpose**: Build sector demand mapping
- **Returns**: Dictionary mapping sectors to demand scores
- **Features**:
  - Text to numeric conversion
  - Common sector mappings
  - Score bounds (0-1)

```python
def compute_score(candidate_skills: List[str], internship_skills: List[str], sector_norm: str, sector_demand: Dict[str, float], weights: Dict[str, float]) -> (float, List[str]):
```
- **Purpose**: Calculate recommendation score
- **Parameters**: Skills, sector, demand, weights
- **Returns**: Score and reasons tuple
- **Formula**: w_skill * sim + w_sector * sector_score + w_demand * demand_score

### **Main Recommendation Function**
```python
def recommend_for_candidate(candidate_id: str, data: Dict[str, pd.DataFrame], top_k: int = 10, weights: Optional[Dict[str, float]] = None, location_filter: Optional[str] = None) -> List[Recommendation]:
```
- **Purpose**: Generate personalized recommendations
- **Parameters**:
  - `candidate_id`: User identifier
  - `data`: Processed datasets
  - `top_k`: Number of recommendations
  - `weights`: Scoring weights
  - `location_filter`: Location preference
- **Returns**: List of Recommendation objects
- **Features**:
  - Candidate lookup (ID or email)
  - Location filtering logic
  - Sector filtering
  - Skill overlap calculation
  - Fallback recommendations
  - Score sorting

### **Helper Functions**
```python
def _find_matching_skills(candidate_skills: List[str], job_skills: List[str]) -> List[str]:
```
- **Purpose**: Find matching skills between candidate and job
- **Returns**: List of matching skills
- **Features**: Normalized comparison, partial matching

---

## 📄 **Resume Processing (`resume_processor.py`)**

### **ResumeProcessor Class**
```python
class ResumeProcessor:
```
- **Purpose**: Extract skills from resume files
- **Supported Formats**: PDF, DOC, DOCX

#### **Initialization**
```python
def __init__(self):
```
- **Features**: Comprehensive skill keyword dictionary
- **Categories**:
  - Programming Languages
  - Web Technologies
  - Databases
  - Cloud Platforms
  - Tools & Frameworks
  - Soft Skills

#### **Core Methods**
```python
def process_resume(self, file_path: str) -> dict:
```
- **Purpose**: Main resume processing method
- **Returns**: Dictionary with success status and extracted skills
- **Features**:
  - Format detection
  - Text extraction
  - Skill identification
  - Error handling

```python
def extract_text_from_pdf(self, file_path: str) -> str:
```
- **Purpose**: Extract text from PDF files
- **Returns**: Extracted text string
- **Features**: PyPDF2 integration

```python
def extract_text_from_docx(self, file_path: str) -> str:
```
- **Purpose**: Extract text from DOCX files
- **Returns**: Extracted text string
- **Features**: Multiple library fallbacks

```python
def extract_skills(self, text: str) -> Set[str]:
```
- **Purpose**: Identify skills from text
- **Returns**: Set of identified skills
- **Features**: Keyword matching, normalization

### **Standalone Functions**
```python
def process_resume_file(file_path: str) -> dict:
```
- **Purpose**: Convenience function for resume processing
- **Returns**: Processing result dictionary

```python
def get_skill_suggestions_from_resume(file_path: str) -> List[str]:
```
- **Purpose**: Get skill suggestions from resume
- **Returns**: List of suggested skills

---

## 🎨 **Frontend JavaScript (`script.js`)**

### **Core Functions**
```python
function initializeApp():
```
- **Purpose**: Initialize application features
- **Calls**: Form validation and animation setup

```python
function setupFormValidation():
```
- **Purpose**: Setup form validation for login and questionnaire
- **Features**: Event listeners for form submission

### **Validation Functions**
```python
function validateLoginForm():
```
- **Purpose**: Validate login form fields
- **Returns**: Boolean validation result
- **Features**: Email and password validation

```python
function validateQuestionnaireForm():
```
- **Purpose**: Validate questionnaire form
- **Returns**: Boolean validation result
- **Features**: Skills and sector selection validation

### **Utility Functions**
```python
function showError(field, message):
```
- **Purpose**: Display field-specific error messages
- **Features**: Dynamic error creation, styling

```python
function clearErrors():
```
- **Purpose**: Clear all form errors
- **Features**: Error removal, field styling reset

```python
function setupAnimations():
```
- **Purpose**: Setup UI animations
- **Features**: Card fade-in, button hover effects

---

## 📊 **Data Structures**

### **Session Data**
- `user_id`: User identifier
- `user_email`: User email address
- `user_name`: User display name
- `user_skills`: User skills string
- `user_location`: User location preference

### **Form Data**
- **Login**: name, email, password, confirm_password, skills, sector_interest, location_pref, resume
- **Questionnaire**: skills (list), sector_interest (list), location_pref
- **Settings**: name, email, skills (list), sector_interest (list), location_pref, password fields

### **Recommendation Data**
- **Input**: candidate_id, datasets, top_k, weights, location_filter
- **Output**: List of Recommendation objects with scores and reasons

---

## 🔧 **Configuration**

### **Flask Configuration**
- `SECRET_KEY`: Session security
- `template_folder`: Template directory
- `static_folder`: Static files directory
- `DEBUG`: Development mode

### **Data Configuration**
- **Excel Files**: candidates, internships, skills, market, education
- **Data Directory**: Multiple fallback paths
- **Encoding**: UTF-8
- **Engine**: openpyxl preferred

### **Recommendation Weights**
- **Skills**: 0.6 (60%)
- **Sector**: 0.2 (20%)
- **Market**: 0.2 (20%)

---

## 🚀 **Application Flow**

1. **Startup**: `create_app()` → Load data → Initialize services
2. **Authentication**: Login/Register → Session creation
3. **Profile**: Questionnaire → Skills/Sector selection
4. **Recommendations**: Engine processing → Results display
5. **Management**: Settings → Profile updates

---

## 📝 **Notes**

- **Error Handling**: Comprehensive try-catch blocks with logging
- **Data Validation**: Multiple validation layers
- **Security**: Session management, input sanitization
- **Performance**: Efficient DataFrame operations
- **Extensibility**: Modular design with clear interfaces
- **Maintainability**: Well-documented functions with type hints

This documentation provides a complete overview of all functions, classes, and extensions used in the Internship Recommendation Engine codebase.
