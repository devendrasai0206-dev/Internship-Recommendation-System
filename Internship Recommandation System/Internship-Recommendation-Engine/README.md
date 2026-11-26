# Internship Recommendation Engine

A Flask-based internship recommendation web application that matches candidates with opportunities using their resume, skills, sector interests, location preferences, and market data.

The project combines authentication, resume processing, profile management, rule-based career suggestions, and personalized recommendation filtering in a responsive web interface.

## Features

- Candidate registration and login
- PDF, DOC, and DOCX resume upload and text extraction
- Resume-based career goal suggestions
- Skills, sector, and location preference selection
- Personalized internship recommendations
- User settings and password management
- Career roadmap view
- SQLite-backed candidate data
- Responsive HTML, CSS, and JavaScript interface

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Data:** Pandas, NumPy, SQLite
- **Resume Processing:** PyPDF2, python-docx, docx2txt
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Notebooks:** Jupyter Notebook

## Repository Location

The application is located in:

```text
Internship Recommandation System/Internship-Recommendation-Engine/
```

Run commands from this directory.

## Getting Started

### Prerequisites

- Python 3.8 or newer
- pip
- A virtual environment is recommended

### Installation

```bash
cd "Internship Recommandation System/Internship-Recommendation-Engine"

python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### Run the Application

```bash
python run.py
```

Then open:

```text
http://127.0.0.1:5000
```

Alternative entry point:

```bash
python src/main.py
```

## Configuration

Set a custom Flask secret key when deploying:

```bash
# Windows PowerShell
$env:SECRET_KEY="replace-with-a-secure-random-key"

# macOS/Linux
export SECRET_KEY="replace-with-a-secure-random-key"
```

The application defaults to a development secret key and will use port `5000` when no `PORT` environment variable is set.

## Project Structure

```text
Internship-Recommendation-Engine/
├── notebooks/       # Data exploration and analysis notebooks
├── src/
│   ├── ai_utils.py          # Career goal suggestion logic
│   ├── auth.py              # Authentication and profile management
│   ├── main.py              # Flask routes and application factory
│   ├── recommender.py       # Recommendation scoring logic
│   ├── resume_processor.py   # Resume text extraction
│   └── utils.py             # Dataset loading and preprocessing
├── static/
│   ├── css/                 # Stylesheets
│   └── js/                  # Browser-side scripts
├── templates/              # Flask HTML templates
├── requirements.txt         # Python dependencies
├── run.py                   # Command-line application launcher
├── start.bat               # Windows start script
└── start.sh                # Linux/macOS start script
```

## How It Works

1. A candidate registers and uploads a resume.
2. Resume text is extracted and analyzed.
3. The candidate selects skills, sector interests, and a preferred location.
4. The recommender compares the candidate profile with available internship records.
5. Ranked recommendations are returned with matching details and scores.

The recommendation logic is implemented in `src/recommender.py`, while Flask routes and application setup are in `src/main.py`.

## Data

The application loads and preprocesses candidate, internship, skills, market, and education data through `src/utils.py`. The repository may include datasets or generated database files used for local development.

If you modify the source datasets, restart the application so the data-loading and preprocessing code runs again.

## Development

Common checks and imports:

```bash
python -c "from src.main import create_app; app = create_app(); print(app.name)"
python -c "from src.auth import AuthService; print('Auth module loaded')"
python -c "from src.recommender import recommend_for_candidate; print('Recommender module loaded')"
```

Recommended development setup:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py --debug --reload
```

On Windows, replace `source venv/bin/activate` with `venv\Scripts\activate`.

## Production

For a basic production-style launch:

```bash
gunicorn -w 4 -b 0.0.0.0:8000 "src.main:create_app()"
```

Set `SECRET_KEY` and restrict debug mode in production. The repository does not define a production-specific secrets manager or deployment configuration.

## Notes

- `requirements.txt` contains both core and optional packages. Some optional services, such as Redis or Celery, are not required for basic local usage.
- `node_modules/` and `package-lock.json` are present, but the active application is primarily Python and Flask-based.
- The README is intended as a starting guide; run the application locally to verify any additional dataset or environment requirements.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make and test your changes.
4. Open a pull request with a clear description.

## License

No license file is currently included in this repository. Contact the repository owner for reuse or contribution terms.
