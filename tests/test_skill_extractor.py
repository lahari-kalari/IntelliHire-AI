
from src.preprocessing.skill_extractor import (
    extract_skills,
    get_total_skills
)


def test_skill_extraction():

    resume_text = """
    I have experience in Python, Java,
    Machine Learning, Deep Learning,
    SQL, Pandas and TensorFlow.
    """

    skills = extract_skills(resume_text)

    assert "Python" in skills["Programming Languages"]
    assert "Machine Learning" in skills["AI and Machine Learning"]
    assert "Sql" in skills["Data Skills"]


def test_total_skills():

    skills = {
        "Programming Languages": ["Python", "Java"],
        "Data Skills": ["SQL"]
    }

    assert get_total_skills(skills) == 3


def test_empty_resume():

    assert extract_skills("") == {}
