import re

def extract_experience(text):
    """
    Extract years of experience from resume text.
    Example: '3 years', '5+ years'
    """
    text = text.lower()

    match = re.search(r'(\d+)\+?\s*years?', text)

    if match:
        return int(match.group(1))

    return 0


def calculate_score(skill_score, semantic_score, experience_years):
    """
    Final score out of 100
    Skills = 40%
    Semantic = 40%
    Experience = 20%
    """

    experience_score = min(experience_years * 10, 20)

    final_score = (
        (skill_score * 0.4) +
        (semantic_score * 0.4) +
        experience_score
    )

    return round(final_score, 2), experience_score