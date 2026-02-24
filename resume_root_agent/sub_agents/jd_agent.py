from typing import List

class JDAnalyzerAgent:
    """
    Extracts required skills from job description text.
    """

    def __init__(self):
        pass

    def extract_skills(self, jd_text: str) -> List[str]:
        """
        Very simple skill extraction logic.
        """
        # Simple keyword-based extraction for safety
        common_skills = [
            "python", "java", "react", "node", "sql",
            "mongodb", "aws", "docker", "kubernetes",
            "machine learning", "data science"
        ]

        jd_text_lower = jd_text.lower()

        extracted = [skill for skill in common_skills if skill in jd_text_lower]

        return extracted