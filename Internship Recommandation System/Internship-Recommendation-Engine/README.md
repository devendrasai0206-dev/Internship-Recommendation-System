# 🎯 Internship Recommendation Engine

A comprehensive Flask web application that intelligently matches candidates with internship opportunities based on their skills, preferences, and current market demand. The system uses advanced recommendation algorithms to provide personalized internship suggestions.

## ✨ Features

- **🔐 User Authentication**: Secure registration and login system
- **📋 Smart Questionnaire**: Interactive preference collection with checkboxes
- **🎯 Personalized Recommendations**: AI-powered matching based on skills, sector interest, and location
- **📊 Market Analysis**: Real-time market demand integration
- **💾 Data Persistence**: SQLite database for user data and analytics
- **📈 Analytics Dashboard**: Comprehensive data exploration and insights
- **🎨 Modern UI**: Responsive design with smooth animations
- **🔍 Advanced Filtering**: Filter recommendations by score, sector, and location

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Internship-Recommendation-Engine
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare data files**
   Place your Excel data files in the `data/` directory:
   - `Candidate_Details.xlsx`
   - `Internship_Details.xlsx`
   - `Skills_Details.xlsx`
   - `Market_Details.xlsx`
   - `Location_Details.xlsx`

5. **Run the application**
   ```bash
   python -m src.main
   ```

6. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## 📁 Project Structure

```
Internship-Recommendation-Engine/
├── src/                    # Source code
│   ├── main.py            # Flask application entry point
│   ├── auth.py            # Authentication and user management
│   ├── recommender.py     # Recommendation algorithm
│   ├── utils.py           # Utility functions and data processing
│   └── db.py              # Database operations
├── templates/             # HTML templates
│   ├── index.html         # Home page
│   ├── login.html         # Login page
│   ├── register.html      # Registration page
│   ├── questionnaire.html # Preference questionnaire
│   └── results.html       # Recommendations display
├── static/                # Static assets
│   ├── css/
│   │   └── style.css      # Styling
│   ├── js/
│   │   └── script.js      # Frontend interactions
│   └── images/            # Images and logos
├── data/                  # Excel data files
├── notebooks/             # Jupyter notebooks
│   └── data_exploration.ipynb
├── models/                # Trained models
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🔧 Configuration

### Data Format Requirements

#### Candidate Details (`Candidate_Details.xlsx`)
| Column | Type | Description |
|--------|------|-------------|
| `Candidate_ID` | String | Unique candidate identifier |
| `Name` | String | Candidate's full name |
| `Email` | String | Email address |
| `Password` | String | Encrypted password |
| `Skills` | String | Comma-separated skills |
| `Sector_interest` | String | Preferred industry sectors |
| `Location_Pref` | String | Preferred work location |
| `Education` | String | Education level |

#### Internship Details (`Internship_Details.xlsx`)
| Column | Type | Description |
|--------|------|-------------|
| `Internship_ID` | String | Unique internship identifier |
| `Title` | String | Internship title |
| `Sector` | String | Industry sector |
| `Required_Skills` | String | Comma-separated required skills |
| `Location` | String | Work location |
| `Company` | String | Company name |
| `Stipend (₹ per month)` | Number | Monthly stipend |

#### Skills Details (`Skills_Details.xlsx`)
| Column | Type | Description |
|--------|------|-------------|
| `Common_Skills` | String | Comma-separated common skills |
| `Sector` | String | Associated sector |

#### Market Details (`Market_Details.xlsx`)
| Column | Type | Description |
|--------|------|-------------|
| `Sector` | String | Industry sector |
| `Demand_Level` | String | Market demand level |
| `Avg_Stipend (₹)` | Number | Average stipend for sector |

## 🧠 Recommendation Algorithm

The recommendation system uses a multi-factor scoring approach:

### Scoring Components

1. **Skill Overlap (60%)**
   - Jaccard similarity between candidate skills and required skills
   - Cosine similarity for partial skill matching
   - Case-insensitive matching with normalization

2. **Sector Match (20%)**
   - Binary match if candidate's sector interest aligns with internship sector
   - Weighted by candidate's sector preference strength

3. **Market Demand (20%)**
   - Based on current market demand for the sector
   - Normalized demand scores from market data

### Formula
```
Final Score = (Skill_Score × 0.6) + (Sector_Score × 0.2) + (Market_Score × 0.2)
```

## 🎯 Usage Guide

### For Candidates

1. **Registration**
   - Visit the registration page
   - Provide basic information (name, email, password)
   - Click "Register" to create account

2. **Login**
   - Use your email and password to log in
   - System will redirect to questionnaire if profile incomplete

3. **Complete Questionnaire**
   - Select your technical skills
   - Choose industry interests
   - Specify work preferences
   - Enter location preferences
   - Submit to update your profile

4. **View Recommendations**
   - Click "View Recommendations" on home page
   - Browse personalized internship suggestions
   - Use filters to narrow down results

### For Administrators

1. **Data Management**
   - Update Excel files in `data/` directory
   - Restart application to load new data
   - Use database tools for advanced data management

2. **Analytics**
   - Run `notebooks/data_exploration.ipynb` for insights
   - Check database statistics via `db.py`
   - Monitor user engagement and recommendation effectiveness

## 🛠️ Development

### Adding New Features

1. **Backend Changes**
   - Modify relevant files in `src/` directory
   - Update database schema in `db.py` if needed
   - Test changes with sample data

2. **Frontend Changes**
   - Update HTML templates in `templates/`
   - Modify CSS in `static/css/style.css`
   - Add JavaScript functionality in `static/js/script.js`

3. **Database Changes**
   - Update `DatabaseManager` class in `db.py`
   - Create migration scripts for schema changes
   - Test with sample data

### Testing

```bash
# Run the application
python -m src.main

# Test registration
python -c "from src.auth import AuthService; auth = AuthService(); print('Auth service loaded successfully')"

# Test recommendation engine
python -c "from src.recommender import recommend_for_candidate; print('Recommender loaded successfully')"
```

## 📊 Analytics and Insights

### Data Exploration Notebook

The `notebooks/data_exploration.ipynb` notebook provides comprehensive analysis:

- **Dataset Overview**: Shape, structure, and basic statistics
- **Candidate Analysis**: Skills distribution, sector interests, location preferences
- **Internship Analysis**: Sector distribution, required skills, stipend analysis
- **Market Analysis**: Demand levels, average stipends by sector
- **Recommendation Insights**: Skill overlap analysis, matching effectiveness
- **Data Quality Assessment**: Missing values, duplicates, consistency checks
- **Improvement Recommendations**: Actionable insights for system enhancement

### Key Metrics

- **Skill Overlap Percentage**: Measures alignment between candidate skills and job requirements
- **Recommendation Accuracy**: Tracks how well recommendations match user preferences
- **User Engagement**: Monitors questionnaire completion rates and recommendation views
- **Market Coverage**: Analyzes how well the system covers different sectors and locations

## 🔒 Security Features

- **Password Hashing**: Secure password storage using industry-standard methods
- **Session Management**: Secure session handling with configurable timeouts
- **Input Validation**: Comprehensive form validation and sanitization
- **SQL Injection Protection**: Parameterized queries and input sanitization
- **XSS Protection**: Output encoding and content security policies

## 🚀 Deployment

### Production Deployment

1. **Environment Setup**
   ```bash
   export SECRET_KEY="your-secret-key-here"
   export FLASK_ENV="production"
   ```

2. **Database Setup**
   ```bash
   # Initialize production database
   python -c "from src.db import DatabaseManager; db = DatabaseManager('production.db')"
   ```

3. **Web Server**
   ```bash
   # Using Gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 src.main:app
   
   # Using uWSGI
   uwsgi --http :8000 --module src.main:app
   ```

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["python", "-m", "src.main"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:

1. Check the [Issues](https://github.com/your-repo/issues) page
2. Review the documentation in `notebooks/data_exploration.ipynb`
3. Contact the development team

## 🔮 Future Enhancements

- **Machine Learning Integration**: Advanced ML models for better recommendations
- **Real-time Updates**: Live data synchronization and updates
- **Mobile App**: Native mobile application for better accessibility
- **Advanced Analytics**: More sophisticated analytics and reporting
- **API Development**: RESTful API for third-party integrations
- **Multi-language Support**: Internationalization and localization
- **Social Features**: User profiles, reviews, and social sharing
- **Application Tracking**: Built-in application management system

## 📈 Performance Optimization

- **Caching**: Implement Redis caching for frequently accessed data
- **Database Indexing**: Optimize database queries with proper indexing
- **CDN Integration**: Use CDN for static assets
- **Load Balancing**: Implement load balancing for high-traffic scenarios
- **Monitoring**: Add application performance monitoring and logging

---

**Built with ❤️ for better internship matching**


