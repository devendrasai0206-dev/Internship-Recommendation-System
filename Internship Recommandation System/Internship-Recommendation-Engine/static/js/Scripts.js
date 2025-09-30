/**
 * Frontend JavaScript for Internship Recommendation Engine
 * Handles form interactions and user experience enhancements
 */

// DOM Content Loaded Event
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

/**
 * Initialize the application
 */
function initializeApp() {
    setupFormValidation();
    setupAnimations();
}

/**
 * Setup form validation and enhancement
 */
function setupFormValidation() {
    // Login form validation
    const loginForm = document.querySelector('form[action*="login"]');
    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            if (!validateLoginForm()) {
                e.preventDefault();
            }
        });
    }

    // Questionnaire form validation
    const questionnaireForm = document.querySelector('form[action*="questionnaire"]');
    if (questionnaireForm) {
        questionnaireForm.addEventListener('submit', function(e) {
            if (!validateQuestionnaireForm()) {
                e.preventDefault();
            }
        });
    }
}

/**
 * Validate login form
 */
function validateLoginForm() {
    const email = document.getElementById('email');
    const password = document.getElementById('password');
    
    let isValid = true;
    
    clearErrors();
    
    if (!email.value.trim()) {
        showError(email, 'Email is required');
        isValid = false;
    }
    
    if (!password.value) {
        showError(password, 'Password is required');
        isValid = false;
    }
    
    return isValid;
}

/**
 * Validate questionnaire form
 */
function validateQuestionnaireForm() {
    const skillsCheckboxes = document.querySelectorAll('input[name="skills"]:checked');
    const sectorCheckboxes = document.querySelectorAll('input[name="sector_interest"]:checked');
    
    let isValid = true;
    
    clearErrors();
    
    if (skillsCheckboxes.length === 0) {
        showError(document.querySelector('.questionnaire-section h3'), 'Please select at least one skill');
        isValid = false;
    }
    
    if (sectorCheckboxes.length === 0) {
        showError(document.querySelectorAll('.questionnaire-section h3')[1], 'Please select at least one industry interest');
        isValid = false;
    }
    
    return isValid;
}

/**
 * Show error message for a field
 */
function showError(field, message) {
    const errorDiv = document.createElement('div');
    errorDiv.className = 'field-error';
    errorDiv.textContent = message;
    errorDiv.style.color = '#dc3545';
    errorDiv.style.fontSize = '0.875rem';
    errorDiv.style.marginTop = '0.25rem';
    
    field.parentNode.appendChild(errorDiv);
    field.style.borderColor = '#dc3545';
}

/**
 * Clear all error messages
 */
function clearErrors() {
    const errors = document.querySelectorAll('.field-error');
    errors.forEach(error => error.remove());
    
    const fields = document.querySelectorAll('input, select, textarea');
    fields.forEach(field => {
        field.style.borderColor = '';
    });
}

/**
 * Setup animations and transitions
 */
function setupAnimations() {
    // Fade in effect for cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });
    
    // Button hover effects
    const buttons = document.querySelectorAll('button, .submit-btn');
    buttons.forEach(button => {
        button.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
            this.style.boxShadow = '0 4px 8px rgba(0,0,0,0.2)';
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = '';
        });
    });
}

// CSS for animations
const style = document.createElement('style');
style.textContent = `
    .card {
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    .card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    .field-error {
        animation: shake 0.5s ease-in-out;
    }
    
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }
`;
document.head.appendChild(style);