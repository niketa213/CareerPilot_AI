import re
from typing import Dict, List, Any
from utils import clean_text

# Expanded ATS keywords for better coverage
ATS_KEYWORDS = [
    "python", "sql", "machine learning", "data analysis", "communication",
    "excel", "streamlit", "pandas", "numpy", "scikit-learn",
    "problem solving", "deep learning", "nlp", "power bi", "tableau", 
    "git", "aws", "docker"
]

ROLE_MAP = {
    "data analyst": ["sql", "excel", "data analysis", "pandas", "power bi", "tableau"],
    "ml engineer": ["python", "machine learning", "scikit-learn", "deep learning", "nlp", "pandas", "numpy"],
    "software developer": ["python", "problem solving", "communication", "sql", "git", "aws", "docker"],
    "business analyst": ["excel", "sql", "communication", "data analysis", "tableau"],
}

def _extract_matched_keywords(text: str, keywords: List[str]) -> List[str]:
    """Helper function to perform case-insensitive whole-word matching."""
    matched = []
    for kw in keywords:
        # Uses word boundaries (\b) to avoid partial matches (e.g., 'sql' in 'mosquitos')
        # Escapes special characters in keywords (like scikit-learn) safely
        pattern = r'\b' + re.escape(kw) + r'\b'
        if re.search(pattern, text, re.IGNORECASE):
            matched.append(kw)
    return matched

def score_resume(text: str) -> Dict[str, Any]:
    """Scores the resume against the global ATS keyword list."""
    cleaned = clean_text(text)
    matched = _extract_matched_keywords(cleaned, ATS_KEYWORDS)
    missing = [kw for kw in ATS_KEYWORDS if kw not in matched]
    
    # Calculate score safely
    score = int((len(matched) / len(ATS_KEYWORDS)) * 100) if ATS_KEYWORDS else 0

    if score >= 80:
        verdict = "Excellent"
    elif score >= 60:
        verdict = "Good"
    elif score >= 40:
        verdict = "Average"
    else:
        verdict = "Needs Improvement"

    return {
        "score": score, 
        "matched": matched, 
        "missing": missing, 
        "verdict": verdict
    }

def recommend_role(text: str) -> Dict[str, Any]:
    """
    Analyzes the resume against ROLE_MAP, returning the primary recommendation 
    and a breakdown of compatibility scores for all roles.
    """
    cleaned = clean_text(text)
    role_scores = {}
    
    for role, kws in ROLE_MAP.items():
        matched_kws = _extract_matched_keywords(cleaned, kws)
        # Calculate fit percentage specifically for this role
        match_percentage = int((len(matched_kws) / len(kws)) * 100) if kws else 0
        
        role_scores[role] = {
            "match_percentage": match_percentage,
            "matched_keywords": matched_kws,
            "missing_keywords": [kw for kw in kws if kw not in matched_kws]
        }
    
    # Sort roles by highest match percentage
    sorted_roles = sorted(role_scores.items(), key=lambda x: x[1]["match_percentage"], reverse=True)
    
    # Determine best role (fallback to Generalist if no keywords match at all)
    best_role = "Generalist"
    if sorted_roles and sorted_roles[0][1]["match_percentage"] > 0:
        best_role = sorted_roles[0][0]
        
    return {
        "primary_recommendation": best_role,
        "role_breakdown": role_scores
    }

def analyze_resume(text: str) -> Dict[str, Any]:
    """Master function that combines scoring and role recommendations into one payload."""
    return {
        "ats_analysis": score_resume(text),
        "role_analysis": recommend_role(text)
    }