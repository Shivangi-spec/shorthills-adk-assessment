from typing import List
from resume_root_agent.tools.match_score import calculate_match_score


class ResumeAnalyzerAgent:
    """
    Compares resume skills with required skills.
    """

    def __init__(self):
        pass

    def analyze_resume(self, required_skills: List[str], resume_text: str) -> dict:

        resume_text_lower = resume_text.lower()

        resume_skills = [
            skill for skill in required_skills
            if skill in resume_text_lower
        ]

        result = calculate_match_score(required_skills, resume_skills)

        return result
