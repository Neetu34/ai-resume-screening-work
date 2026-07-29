import streamlit as st

from resume_parser import extract_resume_text
from jd_matcher import analyze_resume_against_jd


# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)


# -------------------------------
# Application Title
# -------------------------------

st.title("📄 AI Resume Screening System")

st.write(
    "Upload a resume and enter a Job Description "
    "to get an AI-powered resume evaluation."
)


# -------------------------------
# Sidebar
# -------------------------------

with st.sidebar:

    st.header("About")

    st.write(
        "This application uses Python, "
        "Streamlit, LangChain, and Google Gemini "
        "to compare resumes with job descriptions."
    )

    st.info(
        "Your Gemini API key is stored securely "
        "in the .env file."
    )


# -------------------------------
# Resume Upload
# -------------------------------

st.subheader("1️⃣ Upload Resume")

uploaded_file = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"]
)


# -------------------------------
# Job Description
# -------------------------------

st.subheader("2️⃣ Enter Job Description")

job_description = st.text_area(
    "Paste the Job Description here",
    height=250,
    placeholder=(
        "Example:\n"
        "We are looking for a Python Developer "
        "with experience in Python, SQL, "
        "Machine Learning and LangChain..."
    )
)


# -------------------------------
# Analyze Button
# -------------------------------

if st.button(
    "🔍 Analyze Resume",
    use_container_width=True
):

    # Check Resume

    if uploaded_file is None:

        st.error(
            "Please upload a PDF resume."
        )

        st.stop()


    # Check Job Description

    if not job_description.strip():

        st.error(
            "Please enter a Job Description."
        )

        st.stop()


    # Extract Resume Text

    with st.spinner(
        "📖 Extracting resume text..."
    ):

        try:

            resume_text = extract_resume_text(
                uploaded_file
            )

        except Exception as e:

            st.error(
                f"❌ {str(e)}"
            )

            st.stop()


    # Display Extracted Text

    with st.expander(
        "View Extracted Resume Text"
    ):

        st.text(resume_text)


    # AI Analysis

    with st.spinner(
        "🤖 AI is analyzing the resume..."
    ):

        try:

            result = analyze_resume_against_jd(
                resume_text,
                job_description
            )

            st.success(
                "Resume analysis completed successfully!"
            )

            st.subheader(
                "📊 AI Resume Screening Result"
            )

            st.markdown(result)


        except Exception as e:

            st.error(
                f"❌ Analysis Error: {str(e)}"
            )