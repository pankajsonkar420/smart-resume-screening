import re

# Predefined technical skills
SKILLS = [
    "python", "java", "c++", "c", "sql", "mysql", "postgresql",
    "html", "css", "javascript", "react", "node.js", "django",
    "flask", "streamlit", "pandas", "numpy", "scikit-learn",
    "machine learning", "deep learning", "tensorflow", "keras",
    "git", "github", "excel", "power bi", "aws", "azure"
]

def extract_skills(text):
    """Extract matching skills from text."""
    text = text.lower()
    found = []

    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found.append(skill)

    return sorted(list(set(found)))

def skill_match(resume_text, jd_text):
    """Compare resume skills with job description skills."""
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched = list(set(resume_skills) & set(jd_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    score = 0
    if len(jd_skills) > 0:
        score = round((len(matched) / len(jd_skills)) * 100, 2)

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched": matched,
        "missing": missing,
        "score": score
    }