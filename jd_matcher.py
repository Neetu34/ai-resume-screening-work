import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from prompts import RESUME_ANALYSIS_PROMPT


load_dotenv()


def analyze_resume_against_jd(resume_text, job_description):
    """
    Compare a resume against a job description
    using Google Gemini through LangChain.
    """

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY is missing. "
            "Please add it to your .env file."
        )

    try:

        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=api_key,
            temperature=0.2
        )

        prompt = ChatPromptTemplate.from_template(
            RESUME_ANALYSIS_PROMPT
        )

        chain = prompt | llm

        response = chain.invoke(
            {
                "resume_text": resume_text,
                "job_description": job_description
            }
        )

        return response.content

    except Exception as e:

        error_message = str(e)

        if "API" in error_message or "api" in error_message:
            raise Exception(
                "Gemini API error. Please check your API key."
            )

        if "connection" in error_message.lower():
            raise Exception(
                "Network connection error. "
                "Please check your internet connection."
            )

        raise Exception(
            f"AI analysis failed: {error_message}"
        )