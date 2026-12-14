
import pytest

from src.matching.job_matcher import (
    calculate_similarity,
    analyze_job_match
)


def test_similarity():

    score = calculate_similarity(
        "Python machine learning SQL",
        "Python machine learning SQL"
    )

    assert score > 0


def test_job_matching():

    resume = """
    Python developer with experience in
    Machine Learning, SQL and Pandas.
    """

    job = """
    Required skills: Python, Machine Learning,
    SQL, TensorFlow and Deep Learning.
    """

    result = analyze_job_match(resume, job)

    assert result["match_percentage"] > 0
    assert "python" in result["matched_skills"]
    assert "tensorflow" in result["missing_skills"]


def test_empty_resume():

    with pytest.raises(ValueError):
        analyze_job_match(
            "",
            "Python Machine Learning"
        )


def test_empty_job():

    with pytest.raises(ValueError):
        analyze_job_match(
            "Python Machine Learning",
            ""
        )
