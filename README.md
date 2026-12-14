## Live Demo

Try IntelliHire AI here:

https://intellihire-ai-5uhshpwx4f66t3rkxzz3bh.streamlit.app

# IntelliHire AI – Smart Resume Screening & Job Recommendation System

## Overview

IntelliHire AI is a smart recruitment platform developed using Python and Streamlit. It helps analyze candidate resumes, identify skills, compare resumes with job descriptions, and recommend suitable career roles.

The system provides an interactive dashboard for resume screening, candidate management, and skill gap analysis.

## Features

- **Resume Analyzer:** Upload PDF resumes and extract text automatically.
- **Skill Extraction:** Identify technical and professional skills from resumes.
- **Job Matching:** Compare resumes with job descriptions and calculate match scores.
- **Job Recommendations:** Suggest suitable career roles based on candidate skills.
- **Candidate Database:** Save, search, filter, and update candidate information.
- **Analytics Dashboard:** Display candidate statistics and skill comparisons.
- **Skill Gap Analysis:** Identify missing skills based on job requirements.

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Cosine Similarity
- PyMuPDF
- SQLite
- Pytest

## Project Structure

```text
IntelliHire-AI/
│
├── data/
├── models/
├── src/
│   ├── preprocessing/
│   ├── matching/
│   └── recommendation/
│
├── database/
│   └── db_manager.py
│
├── tests/
│   ├── conftest.py
│   ├── test_skill_extractor.py
│   └── test_job_matcher.py
│
├── assets/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/lahari-kalari/IntelliHire-AI.git
```

### 2. Navigate to the Project

```bash
cd IntelliHire-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

## Testing

Run automated tests using:

```bash
pytest -v
```

## Current Test Results

**7 automated tests passed successfully.**

## Future Enhancements

- Advanced semantic resume matching.
- Integration with real-time job portals.
- Machine learning-based candidate ranking.
- Resume recommendations and improvement suggestions.
- Secure authentication and candidate data protection.

## Author

**Lahari Kalari**

GitHub: https://github.com/lahari-kalari

## License

This project is developed for educational and portfolio purposes.
