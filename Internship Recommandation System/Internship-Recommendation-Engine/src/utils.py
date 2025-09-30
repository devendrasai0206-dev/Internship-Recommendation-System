from __future__ import annotations

import os
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def resolve_data_dir() -> Path:
    """
    Resolve the directory containing data files using several fallbacks:
    1) DATA_DIR env var (absolute or relative to project root)
    2) <project>/data
    3) <project>/datafile
    4) CWD/data
    5) CWD/datafile
    """
    # 1) Environment variable
    env_dir = os.environ.get("DATA_DIR")
    if env_dir:
        p = Path(env_dir)
        if not p.is_absolute():
            p = (PROJECT_ROOT / p).resolve()
        if p.exists():
            return p

    # 2) project/data
    cand = PROJECT_ROOT / "data"
    if cand.exists():
        return cand

    # 3) project/datafile
    cand = PROJECT_ROOT / "datafile"
    if cand.exists():
        return cand

    # 4) cwd/data
    cand = Path.cwd() / "data"
    if cand.exists():
        return cand

    # 5) cwd/datafile
    cand = Path.cwd() / "datafile"
    if cand.exists():
        return cand

    # Default to project/data even if missing (caller will raise informative error)
    return PROJECT_ROOT / "data"


def get_data_paths() -> Dict[str, Path]:
    """
    Return resolved paths for all expected Excel files.
    """
    data_dir = resolve_data_dir()

    def first_existing(dir_path: Path, variants: List[str]) -> Path:
        # direct check
        for name in variants:
            p = dir_path / name
            if p.exists():
                return p
        # case-insensitive/alternative check over directory listing
        files = {f.name.lower(): f for f in dir_path.glob("*.xls*")}
        for name in variants:
            low = name.lower()
            if low in files:
                return files[low]
        # fallback to first intended path (will raise later with helpful message)
        return dir_path / variants[0]

    candidates_path = first_existing(data_dir, ["Candidate_Details.xlsx"]) 
    internships_path = first_existing(data_dir, ["Internship_Details.xlsx"]) 
    skills_path = first_existing(
        data_dir,
        [
            "Skill_Details.xlsx",
            "Skills_Details.xlsx",
            "skill_details.xlsx",
            "skills_details.xlsx",
        ],
    )
    market_path = first_existing(data_dir, ["Market_Details.xlsx"]) 
    education_path = first_existing(data_dir, ["Education_Details.xlsx", "education_details.xlsx"]) 

    return {
        "candidates": candidates_path,
        "internships": internships_path,
        "skills": skills_path,
        "market": market_path,
        "education": education_path,
    }


def load_excel(path: Path) -> pd.DataFrame:
    if not path.exists():
        parent = path.parent
        existing = []
        if parent.exists():
            existing = sorted(p.name for p in parent.glob("*.xls*"))
        raise FileNotFoundError(
            f"Data file not found: {path}\n"
            f"Checked directory: {parent}\n"
            f"Found files: {existing}"
        )
    # engine openpyxl preferred; fallback to auto
    try:
        return pd.read_excel(path)
    except Exception:
        return pd.read_excel(path, engine="openpyxl")


def load_all_data() -> Dict[str, pd.DataFrame]:
    """
    Load all datasets as pandas DataFrames.
    """
    paths = get_data_paths()
    loaded: Dict[str, pd.DataFrame] = {}
    for key, path in paths.items():
        try:
            loaded[key] = load_excel(path)
        except FileNotFoundError:
            # Treat education as optional; others are required
            if key == "education":
                # Create a default education dataset based on candidates
                if "candidates" in loaded:
                    candidate_ids = loaded["candidates"]["id"].tolist() if "id" in loaded["candidates"].columns else []
                    loaded[key] = pd.DataFrame({
                        "candidate_id": candidate_ids,
                        "degree": ["Bachelor's"] * len(candidate_ids),
                        "major": ["Computer Science"] * len(candidate_ids),
                        "level": ["Undergraduate"] * len(candidate_ids)
                    })
                else:
                    loaded[key] = pd.DataFrame(columns=["candidate_id"])  # empty optional table
            else:
                raise
    return loaded


def normalize_text(value: Optional[str]) -> str:
    if pd.isna(value) or value is None:
        return ""
    return str(value).strip().lower()


def split_list(value: Optional[str]) -> List[str]:
    """
    Split a comma-/semicolon-separated string into a list of normalized tokens.
    """
    text = normalize_text(value)
    if not text:
        return []
    separators = [",", ";", "|", "/"]
    for sep in separators:
        if sep in text:
            parts = [p.strip() for p in text.split(sep)]
            return [p for p in parts if p]
    return [text] if text else []


def ensure_columns(df: pd.DataFrame, required: List[str], name: str) -> None:
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in {name}: {missing}")


def preprocess_data(
    candidates: pd.DataFrame,
    internships: pd.DataFrame,
    skills: pd.DataFrame,
    market: pd.DataFrame,
    education: pd.DataFrame,
) -> Dict[str, pd.DataFrame]:
    """
    Basic normalization for downstream recommendation logic.

    Expected columns (flexible but recommended):
    - candidates: id, email, password, name, skills
    - internships: id, title, sector, skills_required, location, company
    - skills: skill, sector
    - market: sector, demand_score (0-1), trend
    - education: candidate_id, degree, major, level
    """

    def rename_first_match(df: pd.DataFrame, target: str, aliases: List[str]) -> None:
        if target in df.columns:
            return
        for alias in aliases:
            if alias in df.columns:
                df.rename(columns={alias: target}, inplace=True)
                return

    # Normalize candidate columns
    candidates = candidates.copy()
    rename_first_match(candidates, "id", ["candidate_id", "Candidate_ID", "user_id", "User_ID", "ID"]) 
    rename_first_match(candidates, "email", ["Email", "Email_ID", "email_id", "username", "Username", "UserName"]) 
    rename_first_match(candidates, "password", ["Password", "pwd", "Pwd", "passcode", "Passcode"]) 
    rename_first_match(candidates, "skills", ["Skills", "skills_list", "Candidate_Skills"])
    rename_first_match(candidates, "sector_interest", ["Sector_interest", "sector", "Sector", "interest", "Interest"])
    rename_first_match(candidates, "location_pref", ["Location_Pref", "location", "Location", "preference", "Preference"])
    rename_first_match(candidates, "internship_type", ["Interenship_Type", "internship_type", "type", "Type"]) 

    # If email/password still missing, create reasonable defaults so the app can run
    if "email" not in candidates.columns:
        # Use id as the email-like identifier
        if "id" in candidates.columns:
            candidates["email"] = candidates["id"].astype(str)
        else:
            candidates["email"] = [f"user{i+1}" for i in range(len(candidates))]
    if "password" not in candidates.columns:
        candidates["password"] = "password"

    # Normalize internship columns
    internships = internships.copy()
    rename_first_match(internships, "id", ["Internship_ID", "internship_id", "ID"]) 
    rename_first_match(internships, "title", ["Title", "Internship_Title", "Role"]) 
    rename_first_match(internships, "sector", ["Sector", "Domain", "Category"]) 
    rename_first_match(internships, "skills_required", ["Skills_Required", "Required_Skills", "Skills", "skills"]) 
    rename_first_match(internships, "location", ["Location", "City", "Place"]) 
    rename_first_match(internships, "company", ["Company", "Organization", "Org"])
    rename_first_match(internships, "mode", ["Mode", "work_mode", "Work_Mode", "type", "Type"])
    rename_first_match(internships, "duration", ["Duration", "duration", "length", "Length"])
    rename_first_match(internships, "stipend", ["Stipend (₹ per month)", "stipend", "Stipend", "salary", "Salary"])
    rename_first_match(internships, "eligibility", ["Eligibility", "eligibility", "requirements", "Requirements"])
    rename_first_match(internships, "language", ["Language", "language", "languages", "Languages"])
    
    # If company column is missing, create a default one
    if "company" not in internships.columns:
        internships["company"] = "Company " + internships["id"].astype(str) 

    # Normalize skills mapping columns
    skills = skills.copy()
    # The actual data has 'Common_Skills' instead of 'skill'
    rename_first_match(skills, "skill", ["Common_Skills", "Skill", "Skills"]) 
    rename_first_match(skills, "sector", ["Sector", "Domain"]) 

    # Normalize market columns
    market = market.copy()
    rename_first_match(market, "sector", ["Sector", "Domain"]) 
    # The actual data has 'Demand_Level' instead of 'demand_score'
    rename_first_match(market, "demand_score", ["Demand_Level", "Demand_Score", "Demand", "Score"]) 

    # Normalize education columns
    education = education.copy()
    rename_first_match(education, "candidate_id", ["Candidate_ID", "candidate", "id", "ID"]) 

    # Minimal column checks (after renaming)
    for df, cols, name in [
        (candidates, ["id", "email", "password"], "candidates"),
        (internships, ["id", "title"], "internships"),
        (skills, ["skill", "sector"], "skills"),
        (market, ["sector", "demand_score"], "market"),
        (education, ["candidate_id"], "education"),
    ]:
        ensure_columns(df, cols, name)

    # Normalize skill lists
    # Copies already created above

    if "skills" in candidates.columns:
        candidates["skills_list"] = candidates["skills"].apply(split_list)
    else:
        candidates["skills_list"] = [[] for _ in range(len(candidates))]

    if "skills_required" in internships.columns:
        internships["skills_required_list"] = internships["skills_required"].apply(split_list)
    else:
        internships["skills_required_list"] = [[] for _ in range(len(internships))]

    # Normalize sector text
    if "sector" in internships.columns:
        internships["sector_norm"] = internships["sector"].apply(normalize_text)
    else:
        internships["sector_norm"] = ""

    if "sector" in market.columns:
        market["sector_norm"] = market["sector"].apply(normalize_text)
    else:
        market["sector_norm"] = ""

    # Demand score bounds - convert text levels to numeric scores
    if "demand_score" in market.columns:
        # If it's text, convert to numeric
        if market["demand_score"].dtype == 'object':
            demand_mapping = {
                'High': 0.8,
                'Medium': 0.5,
                'Low': 0.2,
                'Very High': 0.9,
                'Very Low': 0.1
            }
            market["demand_score"] = market["demand_score"].map(demand_mapping).fillna(0.5)
        else:
            market["demand_score"] = pd.to_numeric(market["demand_score"], errors="coerce").fillna(0.5)
        market["demand_score"] = market["demand_score"].clip(0, 1)

    # Education index for quick lookup
    if "candidate_id" in education.columns:
        education_index = (
            education.groupby("candidate_id").agg({col: "first" for col in education.columns if col != "candidate_id"})
        )
    else:
        education_index = pd.DataFrame()

    return {
        "candidates": candidates,
        "internships": internships,
        "skills": skills,
        "market": market,
        "education": education,
        "education_index": education_index,
    }


def cosine_similarity(set_a: List[str], set_b: List[str]) -> float:
    """
    Simple cosine-like similarity using Jaccard as a proxy for sparse binary vectors.
    score = |A ∩ B| / sqrt(|A| * |B|)  (bounded 0..1)
    """
    # Normalize and clean skills
    a = set(normalize_text(s) for s in set_a if s and s.strip())
    b = set(normalize_text(s) for s in set_b if s and s.strip())
    
    if not a or not b:
        return 0.0
    
    # Check for partial matches (e.g., "python" matches "python programming")
    intersection = 0
    for skill_a in a:
        for skill_b in b:
            if skill_a in skill_b or skill_b in skill_a or skill_a == skill_b:
                intersection += 1
                break
    
    denom = (len(a) * len(b)) ** 0.5
    if denom == 0:
        return 0.0
    return min(1.0, intersection / denom)


def jaccard_similarity(set_a: List[str], set_b: List[str]) -> float:
    # Normalize and clean skills
    a = set(normalize_text(s) for s in set_a if s and s.strip())
    b = set(normalize_text(s) for s in set_b if s and s.strip())
    
    if not a or not b:
        return 0.0
    
    # Check for partial matches
    intersection = 0
    for skill_a in a:
        for skill_b in b:
            if skill_a in skill_b or skill_b in skill_a or skill_a == skill_b:
                intersection += 1
                break
    
    union = len(a.union(b))
    if union == 0:
        return 0.0
    return intersection / union


def safe_int(value, default: int = 0) -> int:
    try:
        return int(value)
    except Exception:
        return default


