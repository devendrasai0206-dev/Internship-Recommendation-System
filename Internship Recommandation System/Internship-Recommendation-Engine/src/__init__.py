"""
Internship Recommendation Engine

A comprehensive Flask web application that intelligently matches candidates 
with internship opportunities based on their skills, preferences, and current market demand.

This package provides:
- User authentication and management
- Intelligent recommendation algorithms
- Data processing and validation
- Database operations
- Analytics and insights
- Modern web interface

Author: Internship Recommendation Team
Version: 1.0.0
License: MIT
"""

__version__ = "1.0.0"
__author__ = "Internship Recommendation Team"
__email__ = "team@internship-recommender.com"
__license__ = "MIT"

# Import main components
from .main import create_app
from .auth import AuthService
from .recommender import recommend_for_candidate
from .utils import load_all_data, preprocess_data

# Export main functions and classes
__all__ = [
    # Main application
    'create_app',
    
    # Core services
    'AuthService',
    
    # Recommendation engine
    'recommend_for_candidate',
    
    # Data processing
    'load_all_data',
    'preprocess_data',
    
    # Metadata
    '__version__',
    '__author__',
    '__email__',
    '__license__'
]
