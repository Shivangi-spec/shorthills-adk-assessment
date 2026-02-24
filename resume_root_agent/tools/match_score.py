def calculate_match_score(required_skills: list, resume_skills: list) -> dict:
    """
    Calculates percentage match between JD skills and resume skills.
    """

    required_set = set([s.lower() for s in required_skills])
    resume_set = set([s.lower() for s in resume_skills])

    matched = required_set.intersection(resume_set)
    score = (len(matched) / len(required_set)) * 100 if required_set else 0

    return {
        "match_percentage": round(score, 2),
        "matched_skills": list(matched),
        "missing_skills": list(required_set - matched)
    }