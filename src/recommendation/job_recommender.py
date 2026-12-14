
from src.preprocessing.skill_extractor import extract_skills


JOB_ROLES = {
    "AI Engineer": [
        "python",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "tensorflow",
        "pytorch"
    ],
    "Data Scientist": [
        "python",
        "machine learning",
        "sql",
        "pandas",
        "numpy",
        "data analysis"
    ],
    "NLP Engineer": [
        "python",
        "nlp",
        "natural language processing",
        "machine learning",
        "deep learning"
    ],
    "Data Analyst": [
        "python",
        "sql",
        "excel",
        "data analysis",
        "data visualization",
        "power bi"
    ],
    "Python Developer": [
        "python",
        "django",
        "flask",
        "fastapi",
        "sql",
        "git"
    ]
}


def recommend_jobs(resume_text):

    if not resume_text or not resume_text.strip():
        return []

    extracted = extract_skills(resume_text)

    candidate_skills = {
        skill.lower()
        for skills in extracted.values()
        for skill in skills
    }

    recommendations = []

    for role, required_skills in JOB_ROLES.items():

        matched = sorted(
            candidate_skills.intersection(required_skills)
        )

        score = (
            len(matched) / len(required_skills)
        ) * 100

        recommendations.append({
            "job_role": role,
            "match_percentage": round(score, 2),
            "matched_skills": matched,
            "missing_skills": sorted(
                set(required_skills) - candidate_skills
            )
        })

    recommendations.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return recommendations
