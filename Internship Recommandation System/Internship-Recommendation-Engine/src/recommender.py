from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional

import pandas as pd

from .utils import (
    cosine_similarity,
    jaccard_similarity,
    normalize_text,
    split_list,
)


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


def build_sector_to_demand(market: pd.DataFrame) -> Dict[str, float]:
    if "sector" not in market.columns:
        return {}
    demand_map: Dict[str, float] = {}
    for _, row in market.iterrows():
        sector = normalize_text(row.get("sector"))
        # Use Demand_Level instead of demand_score
        demand_level = row.get("Demand_Level", "Medium")
        
        # Convert text demand levels to numeric scores
        demand_mapping = {
            'Very High': 0.9,
            'High': 0.7,
            'Medium': 0.5,
            'Low': 0.3,
            'Very Low': 0.1
        }
        score = demand_mapping.get(demand_level, 0.5)
        
        if sector:
            demand_map[sector] = max(0.0, min(1.0, score))
    
    # Add some common sector mappings
    demand_map["technology"] = demand_map.get("it (software development)", 0.7)
    demand_map["it"] = demand_map.get("it (software development)", 0.7)
    demand_map["marketing"] = demand_map.get("digital marketing", 0.5)
    demand_map["finance"] = 0.6  # Default for finance
    demand_map["design"] = 0.4   # Default for design
    demand_map["engineering"] = 0.6  # Default for engineering
    
    return demand_map


def compute_score(
    candidate_skills: List[str],
    internship_skills: List[str],
    sector_norm: str,
    sector_demand: Dict[str, float],
    weights: Dict[str, float],
) -> (float, List[str]):
    reasons: List[str] = []
    w_skill = weights.get("skills", 0.6)
    w_sector = weights.get("sector", 0.2)
    w_demand = weights.get("market", 0.2)

    sim = jaccard_similarity(candidate_skills, internship_skills)
    reasons.append(f"Skill overlap: {sim:.2f}")

    sector_score = 1.0 if sector_norm and sector_norm in sector_demand else 0.0
    if sector_norm:
        reasons.append(f"Sector match: {sector_norm}")
    demand_score = sector_demand.get(sector_norm, 0.0)
    reasons.append(f"Market demand: {demand_score:.2f}")

    final_score = w_skill * sim + w_sector * sector_score + w_demand * demand_score
    return float(final_score), reasons


def recommend_for_candidate(
    candidate_id: str,
    data: Dict[str, pd.DataFrame],
    top_k: int = 10,
    weights: Optional[Dict[str, float]] = None,
    location_filter: Optional[str] = None,
) -> List[Recommendation]:
    if weights is None:
        weights = {"skills": 0.6, "sector": 0.2, "market": 0.2}

    candidates = data["candidates"]
    internships = data["internships"]
    market = data["market"]

    # locate candidate row by id or email
    cand_row = None
    id_col = "id" if "id" in candidates.columns else None
    for _, row in candidates.iterrows():
        if id_col and str(row[id_col]) == str(candidate_id):
            cand_row = row
            break
        if normalize_text(row.get("email")) == normalize_text(candidate_id):
            cand_row = row
            break
    if cand_row is None:
        raise ValueError("Candidate not found")

    candidate_skills = cand_row.get("skills_list") or split_list(cand_row.get("skills"))
    
    # Debug information
    print(f"DEBUG: Candidate skills: {candidate_skills}")
    print(f"DEBUG: Candidate sector interest: {cand_row.get('sector_interest', 'None')}")
    print(f"DEBUG: Location filter: {location_filter}")
    
    # If no skills selected, return empty list
    if not candidate_skills or len(candidate_skills) == 0:
        print("DEBUG: No skills found for candidate")
        return []

    sector_demand = build_sector_to_demand(market)

    scored: List[Recommendation] = []
    fallback_scored: List[Recommendation] = []
    
    # Get candidate's sector interest for filtering
    candidate_sector_interest = normalize_text(cand_row.get("sector_interest", ""))
    
    # Debug sector filtering
    print(f"DEBUG: Candidate sector interest: {candidate_sector_interest}")
    
    for _, job in internships.iterrows():
        job_skills = job.get("skills_required_list") or split_list(job.get("skills_required"))
        sector_norm = normalize_text(job.get("sector_norm") or job.get("sector"))
        job_location = job.get("location", "")
        
        # Apply location filter if specified
        if location_filter and location_filter.strip():
            # Normalize locations for comparison
            job_location_norm = normalize_text(job_location)
            user_location_norm = normalize_text(location_filter)
            
            # Handle different location preference types
            if user_location_norm in ["delhi", "bangalore", "hyderabad", "chennai", "kolkata", "pune", "ahmedabad", "visakhapatnam", "nashik", "vijayawada", "howrah", "coimbatore", "tiruchirappalli", "mysore", "kochi", "warangal", "guntur", "amaravati"]:
                # Indian cities - show remote positions and matching cities
                if (job_location_norm != "remote" and 
                    user_location_norm not in job_location_norm and
                    job_location_norm not in user_location_norm):
                    continue
            elif user_location_norm in ["new york", "san francisco", "los angeles", "chicago", "boston", "austin", "denver", "miami", "atlanta", "dallas", "portland", "las vegas", "indianapolis", "columbus", "kansas city", "salt lake city", "louisville", "richmond", "hartford", "pittsburgh"]:
                # US cities - show only on-site positions
                if (job_location_norm == "remote" or 
                    (user_location_norm not in job_location_norm and
                     job_location_norm not in user_location_norm)):
                    continue
            elif user_location_norm.startswith("hybrid"):
                # Handle hybrid options
                if user_location_norm == "hybrid":
                    # Show both remote and on-site positions
                    pass  # Don't filter
                elif user_location_norm == "hybrid-india":
                    # Show Indian cities and remote
                    if (job_location_norm != "remote" and 
                        not any(indian_city in job_location_norm for indian_city in 
                               ["mumbai", "delhi", "bangalore", "hyderabad", "chennai", "kolkata", "pune", "ahmedabad", "jaipur", "surat", "lucknow", "kanpur", "nagpur", "indore", "thane", "bhopal", "visakhapatnam", "patna", "vadodara", "ghaziabad", "ludhiana", "agra", "nashik", "faridabad", "meerut", "rajkot", "kalyan", "vasai", "varanasi", "srinagar", "aurangabad", "navi mumbai", "solapur", "vijayawada", "kolhapur", "amritsar", "noida", "ranchi", "howrah", "coimbatore", "raipur", "jabalpur", "gwalior", "chandigarh", "tiruchirappalli", "mysore", "bhubaneswar", "kochi", "bhavnagar", "salem", "warangal", "guntur", "bhiwandi", "amravati", "nanded", "sangli", "malegaon", "ulhasnagar", "jalgaon", "latur", "dhule", "ahmednagar", "ichalkaranji", "parbhani", "jalna", "bhusawal", "panvel", "satara", "beed", "yavatmal", "kamptee", "gondia", "achalpur", "osmanabad", "nandurbar", "wardha", "udgir", "amalner", "akot", "pandharpur", "shirpur", "parli", "pathri", "sangamner", "shahada", "shikrapur", "shrigonda", "shirdi", "raver", "mukhed", "rajura", "vadnagar", "takli", "savner", "sangole", "shirur", "mulgund", "malkapur"])):
                        continue
                elif user_location_norm == "hybrid-us":
                    # Show US cities and remote
                    if (job_location_norm != "remote" and 
                        not any(us_city in job_location_norm for us_city in 
                               ["new york", "san francisco", "los angeles", "chicago", "boston", "seattle", "austin", "denver", "miami", "atlanta", "dallas", "phoenix", "philadelphia", "detroit", "minneapolis", "portland", "las vegas", "nashville", "orlando", "tampa", "charlotte", "raleigh", "indianapolis", "columbus", "milwaukee", "kansas city", "salt lake city", "memphis", "louisville", "birmingham", "richmond", "hartford", "pittsburgh"])):
                        continue
                elif user_location_norm == "hybrid-global":
                    # Show all locations (no filtering)
                    pass
            elif user_location_norm == "other":
                # Show all locations (no filtering)
                pass
            else:
                # Specific location matching
                if (user_location_norm not in job_location_norm and 
                    job_location_norm not in user_location_norm and
                    job_location_norm != "remote"):
                    continue
        # If no location preference, show all locations
        
        # Apply sector filter if candidate has sector preference
        if candidate_sector_interest and candidate_sector_interest.strip():
            # Skip if job sector doesn't match candidate's sector interest
            if (candidate_sector_interest not in sector_norm and 
                sector_norm not in candidate_sector_interest):
                continue
        # If no sector preference, show all sectors
        
        # Only consider internships that have skill overlap with candidate skills
        skill_overlap = jaccard_similarity(candidate_skills, job_skills)
        
        # Debug skill matching for first few internships
        if len(scored) < 3:
            print(f"DEBUG: Job: {job.get('title')} | Sector: {sector_norm} | Required skills: {job_skills}")
            print(f"DEBUG: Skill overlap: {skill_overlap}")
        
        if skill_overlap > 0.0:
            # Has skill overlap - include in main results
            score, reasons = compute_score(candidate_skills, job_skills, sector_norm, sector_demand, weights)
            
            # Find matching skills for highlighting
            matching_skills = _find_matching_skills(candidate_skills, job_skills)
            
            scored.append(
                Recommendation(
                    internship_id=str(job.get("id")),
                    title=str(job.get("title")),
                    company=job.get("company"),
                    sector=job.get("sector"),
                    location=job.get("location"),
                    score=round(score, 4),
                    reasons=reasons,
                    required_skills=job_skills,
                    stipend=job.get("stipend"),
                    duration=job.get("duration", "Not specified"),
                    description=job.get("description", "No description available"),
                )
            )
        elif candidate_sector_interest and sector_norm and candidate_sector_interest in sector_norm:
            # No skill overlap but sector matches - include in fallback results
            # Apply sector filter for fallback as well
            if (candidate_sector_interest in sector_norm or 
                sector_norm in candidate_sector_interest):
                score, reasons = compute_score(candidate_skills, job_skills, sector_norm, sector_demand, weights)
                fallback_scored.append(
                    Recommendation(
                        internship_id=str(job.get("id")),
                        title=str(job.get("title")),
                        company=job.get("company"),
                        sector=job.get("sector"),
                        location=job.get("location"),
                        score=round(score, 4),
                        reasons=reasons,
                        required_skills=job_skills,
                        stipend=job.get("stipend"),
                        duration=job.get("duration", "Not specified"),
                        description=job.get("description", "No description available"),
                    )
                )

    # Sort and combine results
    scored.sort(key=lambda r: r.score, reverse=True)
    fallback_scored.sort(key=lambda r: r.score, reverse=True)
    
    # Return skill-matched results first, then sector-matched fallbacks
    all_results = scored + fallback_scored
    return all_results[: top_k if top_k and top_k > 0 else 10]


def _find_matching_skills(candidate_skills: List[str], job_skills: List[str]) -> List[str]:
    """Find skills that match between candidate and job requirements.
    
    Args:
        candidate_skills: List of candidate's skills
        job_skills: List of job's required skills
        
    Returns:
        List of matching skills
    """
    from .utils import normalize_text
    
    # Normalize skills for comparison
    candidate_normalized = [normalize_text(skill) for skill in candidate_skills if skill and skill.strip()]
    job_normalized = [normalize_text(skill) for skill in job_skills if skill and skill.strip()]
    
    matching_skills = []
    for candidate_skill in candidate_normalized:
        for job_skill in job_normalized:
            if (candidate_skill in job_skill or 
                job_skill in candidate_skill or 
                candidate_skill == job_skill):
                # Return the original job skill name for display
                original_skill = next((s for s in job_skills if normalize_text(s) == job_skill), job_skill)
                if original_skill not in matching_skills:
                    matching_skills.append(original_skill)
                break
    
    return matching_skills


