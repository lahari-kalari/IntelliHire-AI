
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocessing.skill_extractor import extract_skills


def calculate_similarity(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)


def analyze_job_match(resume_text, job_description):

    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    candidate_skills = {
        skill.lower()
        for skills in resume_skills.values()
        for skill in skills
    }

    required_skills = {
        skill.lower()
        for skills in job_skills.values()
        for skill in skills
    }

    matched_skills = sorted(
        candidate_skills.intersection(required_skills)
    )

    missing_skills = sorted(
        required_skills - candidate_skills
    )

    if required_skills:
        skill_score = (
            len(matched_skills) / len(required_skills)
        ) * 100
    else:
        skill_score = 0.0

    text_score = calculate_similarity(
        resume_text,
        job_description
    )

    # Combined matching score
    final_score = (
        0.6 * skill_score +
        0.4 * text_score
    )

    return {
        "match_percentage": round(final_score, 2),
        "skill_score": round(skill_score, 2),
        "text_similarity": text_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "candidate_skills": sorted(candidate_skills),
        "required_skills": sorted(required_skills)
    }
