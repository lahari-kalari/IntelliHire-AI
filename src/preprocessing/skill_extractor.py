
import re

# Technical and professional skill database
SKILL_DATABASE = {
    "Programming Languages": [
        "python", "java", "c", "c++", "javascript", "r"
    ],
    "AI and Machine Learning": [
        "machine learning", "deep learning",
        "artificial intelligence", "nlp",
        "natural language processing",
        "computer vision", "scikit-learn",
        "tensorflow", "pytorch", "xgboost"
    ],
    "Data Skills": [
        "sql", "mysql", "postgresql",
        "pandas", "numpy", "data analysis",
        "data visualization", "excel"
    ],
    "Web Development": [
        "html", "css", "react", "django",
        "flask", "fastapi", "streamlit"
    ],
    "Tools and Platforms": [
        "git", "github", "docker",
        "aws", "azure", "power bi"
    ],
    "Professional Skills": [
        "communication", "teamwork",
        "leadership", "problem solving",
        "critical thinking"
    ]
}


def extract_skills(text):

    if not text or not text.strip():
        return {}

    text = text.lower()

    extracted_skills = {}

    for category, skills in SKILL_DATABASE.items():

        matched_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, text):
                matched_skills.append(skill.title())

        if matched_skills:
            extracted_skills[category] = matched_skills

    return extracted_skills


def get_total_skills(extracted_skills):

    return sum(
        len(skills)
        for skills in extracted_skills.values()
    )
