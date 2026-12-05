
import streamlit as st
import requests

API_URL = "http://localhost:8000/assessments/analyze"

st.set_page_config(
    page_title="VeriFit AI",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 VeriFit AI")
st.subheader("AI-powered Resume and Job Fit Analysis")

st.caption(
    "Analyze your resume, identify skill gaps "
    "and receive personalized career recommendations."
)

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste the job description",
    height=220
)


def format_score(score):
    return f"{score:.1f}%" if score is not None else "N/A"


if st.button("Analyze Match", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        with st.spinner("Analyzing your profile..."):
            try:
                response = requests.post(
                    API_URL,
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    },
                    data={
                        "job_description": job_description
                    },
                    timeout=180
                )

                response.raise_for_status()
                result = response.json()

                st.success("Analysis completed successfully!")

                st.header("Assessment Results")

                st.write(
                    f"**Candidate:** {result['candidate_name']}"
                )

                st.write(
                    f"**Target role:** {result['job_title']}"
                )

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Overall Match",
                    format_score(result["overall_score"])
                )

                col2.metric(
                    "Required Skills",
                    format_score(result["required_skills_score"])
                )

                col3.metric(
                    "Preferred Skills",
                    format_score(result["preferred_skills_score"])
                )

                col4.metric(
                    "Experience",
                    format_score(result["experience_score"])
                )

                st.progress(result["overall_score"] / 100)

                st.divider()

                left, right = st.columns(2)

                with left:
                    st.subheader("Matched Skills")

                    for skill in (
                        result["matched_required_skills"]
                        + result["matched_preferred_skills"]
                    ):
                        st.success(skill)

                with right:
                    st.subheader("Skill Gaps")

                    if result["skill_gaps"]:
                        for skill in result["skill_gaps"]:
                            st.warning(skill)
                    else:
                        st.success("No skill gaps identified.")

                st.subheader("Experience Gap")

                gap = result["experience_gap"]

                if gap is None:
                    st.info("Insufficient experience information.")
                else:
                    st.write(f"{gap:g} years")

                st.divider()

                st.subheader("AI Recommendations")

                for recommendation in result["recommendations"]:
                    st.info(recommendation)

                st.caption(
                    "This assessment is an indicative matching "
                    "score, not a hiring decision."
                )

            except requests.exceptions.Timeout:
                st.error("Analysis timed out. Please try again.")

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to the FastAPI backend.")

            except requests.exceptions.RequestException as error:
                st.error(f"Analysis failed: {error}")
