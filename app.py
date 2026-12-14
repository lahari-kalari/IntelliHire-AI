
import streamlit as st

from src.preprocessing.resume_parser import extract_text_from_pdf
from src.preprocessing.skill_extractor import (
    extract_skills,
    get_total_skills
)
from src.matching.job_matcher import analyze_job_match
from src.recommendation.job_recommender import recommend_jobs
from database.db_manager import (
    create_table,
    save_candidate,
    get_all_candidates,
    update_candidate
)


# Initialize database
create_table()


# Page configuration
st.set_page_config(
    page_title="IntelliHire AI",
    page_icon="🎯",
    layout="wide"
)


# Store extracted resume text
if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""


# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #ffffff;
}
.block-container {
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #172554, #312e81);
    padding: 30px;
    border-radius: 15px;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 38px;
}
.hero p {
    color: #cbd5e1;
    font-size: 17px;
}
div[data-testid="stMetric"] {
    background: #172033;
    padding: 20px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🎯 IntelliHire AI")
st.sidebar.caption("AI-Powered Recruitment Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Resume Analyzer",
        "Job Matching",
        "Job Recommendations",
        "Candidate Database",
        "Analytics Dashboard",
        "Skill Gap Analysis",
        "About Project"
    ]
)


# Dashboard
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>IntelliHire AI</h1>
        <p>Smart Resume Screening & Job Recommendation System</p>
        <p>Discover your career opportunities with Artificial Intelligence.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Platform Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Modules", "4")
    col2.metric("Core Technology", "NLP + ML")
    col3.metric("Platform Status", "Ready")

    st.divider()

    st.subheader("Explore Features")

    a, b = st.columns(2)

    with a:
        st.info("📄 Resume Analysis")
        st.write("Upload and analyze your resume.")

        st.info("🎯 Job Matching")
        st.write("Find jobs based on your skills.")

    with b:
        st.info("🧠 Skill Gap Analysis")
        st.write("Identify missing skills.")

        st.info("📊 Career Recommendations")
        st.write("Explore suitable career paths.")


# Resume Analyzer
elif page == "Resume Analyzer":

    st.title("📄 Resume Analyzer")
    st.write("Upload your PDF resume to extract its content and skills.")

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("Extract Resume Text"):

            with st.spinner("Analyzing your resume..."):

                text, error = extract_text_from_pdf(uploaded_file)

                if error:
                    st.error(error)

                else:
                    st.session_state.resume_text = text
                    st.success("Resume text extracted successfully!")

    # Display extracted resume information
    if st.session_state.resume_text:

        text = st.session_state.resume_text

        st.divider()

        st.subheader("Extracted Resume Content")

        st.text_area(
            "Resume Text",
            value=text,
            height=250
        )

        st.download_button(
            "Download Extracted Text",
            data=text,
            file_name="extracted_resume.txt",
            mime="text/plain"
        )

        st.divider()

        # Extracted Skills
        st.subheader("🧠 Extracted Skills")

        extracted_skills = extract_skills(text)
        total_skills = get_total_skills(extracted_skills)

        st.metric("Total Skills Identified", total_skills)

        if extracted_skills:

            for category, skills in extracted_skills.items():
                st.markdown(f"### {category}")
                st.write(", ".join(skills))

        else:
            st.warning("No matching skills found in this resume.")

        st.divider()

        # Save Candidate Information
        st.subheader("💾 Save Candidate Information")

        candidate_name = st.text_input("Candidate Name")

        if st.button("Save Candidate to Database"):

            if candidate_name.strip():

                save_candidate(
                    candidate_name.strip(),
                    text,
                    total_skills
                )

                st.success("Candidate saved successfully!")

            else:
                st.warning("Please enter the candidate name.")


# Job Matching
elif page == "Job Matching":

    st.title("🎯 AI Job Matching")
    st.write("Compare your resume with a job description.")

    resume_text = st.text_area(
        "Resume Content",
        value=st.session_state.resume_text,
        height=220,
        placeholder="Upload your resume in Resume Analyzer or paste your resume here..."
    )

    job_description = st.text_area(
        "Job Description",
        height=220,
        placeholder="Paste the job requirements here..."
    )

    if st.button("Calculate Job Match", type="primary"):

        if not resume_text.strip():
            st.warning("Please provide your resume content.")

        elif not job_description.strip():
            st.warning("Please enter a job description.")

        else:

            try:
                with st.spinner("Calculating job match..."):

                    result = analyze_job_match(
                        resume_text,
                        job_description
                    )

                st.success("Job matching analysis completed!")

                st.subheader("📊 Job Match Results")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Overall Match",
                    f"{result['match_percentage']}%"
                )

                col2.metric(
                    "Skill Match",
                    f"{result['skill_score']}%"
                )

                col3.metric(
                    "Text Similarity",
                    f"{result['text_similarity']}%"
                )

                st.progress(
                    min(
                        max(result["match_percentage"] / 100, 0.0),
                        1.0
                    )
                )

                st.divider()

                left, right = st.columns(2)

                with left:
                    st.subheader("✅ Matched Skills")

                    if result["matched_skills"]:
                        for skill in result["matched_skills"]:
                            st.write(f"• {skill.title()}")
                    else:
                        st.info("No matching skills found.")

                with right:
                    st.subheader("❌ Missing Skills")

                    if result["missing_skills"]:
                        for skill in result["missing_skills"]:
                            st.write(f"• {skill.title()}")
                    else:
                        st.success("No missing skills found!")

            except ValueError as error:
                st.error(str(error))

            except Exception as error:
                st.error(f"Analysis failed: {error}")


# Job Recommendations
elif page == "Job Recommendations":

    st.title("💼 Job Recommendations")

    st.write(
        "Discover suitable career roles based on your resume skills."
    )

    resume_text = st.text_area(
        "Resume Content",
        value=st.session_state.resume_text,
        height=220,
        placeholder="Paste your resume content here..."
    )

    if st.button("Recommend Jobs", type="primary"):

        if not resume_text.strip():
            st.warning("Please provide your resume content.")

        else:
            recommendations = recommend_jobs(resume_text)

            st.subheader("🎯 Recommended Career Roles")

            for index, job in enumerate(recommendations, start=1):

                with st.container(border=True):

                    st.markdown(
                        f"### {index}. {job['job_role']}"
                    )

                    st.metric(
                        "Skill Match",
                        f"{job['match_percentage']}%"
                    )

                    st.progress(
                        job["match_percentage"] / 100
                    )

                    st.write(
                        "✅ Matched Skills:",
                        ", ".join(job["matched_skills"]) or "None"
                    )

                    st.write(
                        "📌 Skills to Improve:",
                        ", ".join(job["missing_skills"]) or "None"
                    )




# Candidate Database
elif page == "Candidate Database":

    st.title("🗄️ Candidate Database")
    st.write("Search and filter saved candidate information.")

    candidates = get_all_candidates()

    if candidates:

        st.metric("Total Candidates", len(candidates))
        st.divider()

        # Search Candidate
        search_name = st.text_input(
            "🔍 Search Candidate by Name"
        )

        # Minimum Skills Filter
        min_skills = st.number_input(
            "Minimum Number of Skills",
            min_value=0,
            value=0,
            step=1
        )

        # Filter Candidates
        filtered_candidates = [
            candidate for candidate in candidates
            if search_name.lower() in candidate[1].lower()
            and candidate[2] >= min_skills
        ]

        st.subheader("Candidate Search Results")
        st.write(
            f"Found {len(filtered_candidates)} candidate(s)."
        )

        if filtered_candidates:

            # Display Candidate Table
            st.dataframe(
                [
                    {
                        "ID": candidate[0],
                        "Candidate Name": candidate[1],
                        "Total Skills": candidate[2],
                        "Created At": candidate[3]
                    }
                    for candidate in filtered_candidates
                ],
                use_container_width=True
            )

            st.divider()

            # Edit Candidate Details
            st.subheader("✏️ Edit Candidate Details")

            candidate_options = {
                f"{candidate[1]} (ID: {candidate[0]})": candidate
                for candidate in filtered_candidates
            }

            selected_candidate_name = st.selectbox(
                "Select Candidate",
                list(candidate_options.keys())
            )

            selected_candidate = candidate_options[
                selected_candidate_name
            ]

            with st.form("edit_candidate_form"):

                new_name = st.text_input(
                    "Candidate Name",
                    value=selected_candidate[1]
                )

                new_skills = st.number_input(
                    "Total Skills",
                    min_value=0,
                    value=int(selected_candidate[2]),
                    step=1
                )

                update_button = st.form_submit_button(
                    "Update Candidate"
                )

                if update_button:

                    if new_name.strip():

                        update_candidate(
                            selected_candidate[0],
                            new_name.strip(),
                            new_skills
                        )

                        st.success(
                            "Candidate updated successfully!"
                        )

                        st.rerun()

                    else:
                        st.error(
                            "Candidate name cannot be empty."
                        )

        else:
            st.warning("No candidates match your search.")

    else:
        st.info("No candidate records available yet.")

# Skill Gap Analysis
elif page == "Skill Gap Analysis":

    st.title("🧠 Skill Gap Analysis")

    resume_text = st.text_area(
        "Your Resume Skills",
        value=st.session_state.resume_text,
        height=180,
        placeholder="Paste your resume content here..."
    )

    job_description = st.text_area(
        "Target Job Requirements",
        height=180,
        placeholder="Paste the job description here..."
    )

    if st.button("Analyze Skill Gap"):

        if not resume_text.strip() or not job_description.strip():
            st.warning(
                "Please provide both resume content and job requirements."
            )

        else:

            candidate_skills = extract_skills(resume_text)
            required_skills = extract_skills(job_description)

            candidate_set = {
                skill.lower()
                for skills in candidate_skills.values()
                for skill in skills
            }

            required_set = {
                skill.lower()
                for skills in required_skills.values()
                for skill in skills
            }

            missing = sorted(required_set - candidate_set)

            st.subheader("Skill Gap Report")

            if missing:
                st.warning("Skills you may need to improve:")

                for skill in missing:
                    st.write(f"• {skill.title()}")

            else:
                st.success(
                    "All identified required skills are present in your resume!"
                )


# About Project
elif page == "About Project":

    st.title("ℹ️ About IntelliHire AI")

    st.write("""
    IntelliHire AI is an AI-powered resume screening and job
    recommendation system.

    **Main Features:**

    - PDF Resume Text Extraction
    - Automatic Skill Identification
    - Resume and Job Description Matching
    - Job Recommendations
    - Skill Gap Analysis
    - Candidate Database Management

    **Technologies Used:**

    - Python
    - Streamlit
    - Natural Language Processing
    - Scikit-learn
    - TF-IDF
    - Cosine Similarity
    - PyMuPDF
    - SQLite
    """)

# Analytics Dashboard
elif page == "Analytics Dashboard":

    st.title("📊 Analytics Dashboard")

    st.write(
        "Analyze candidate statistics and resume skill distribution."
    )

    candidates = get_all_candidates()

    if candidates:

        total_candidates = len(candidates)

        total_skills = sum(
            candidate[2] for candidate in candidates
        )

        average_skills = round(
            total_skills / total_candidates, 2
        )

        # Summary Metrics
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Candidates",
            total_candidates
        )

        col2.metric(
            "Total Skills Identified",
            total_skills
        )

        col3.metric(
            "Average Skills per Candidate",
            average_skills
        )

        st.divider()

        # Candidate Skills Chart
        st.subheader("📈 Candidate Skills Comparison")

        chart_data = {
            "Candidate": [
                candidate[1] for candidate in candidates
            ],
            "Total Skills": [
                candidate[2] for candidate in candidates
            ]
        }

        st.bar_chart(
            chart_data,
            x="Candidate",
            y="Total Skills"
        )

        st.divider()

        # Candidate Records
        st.subheader("👥 Candidate Overview")

        st.dataframe(
            [
                {
                    "Candidate ID": candidate[0],
                    "Candidate Name": candidate[1],
                    "Total Skills": candidate[2],
                    "Saved Date": candidate[3]
                }
                for candidate in candidates
            ],
            use_container_width=True
        )

    else:

        st.info(
            "No candidate data available. "
            "Upload and save resumes to view analytics."
        )

