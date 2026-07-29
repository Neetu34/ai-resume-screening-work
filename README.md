# 📄 AI Resume Screening System

## Project Overview

The AI Resume Screening System is an intelligent application that analyzes a candidate's resume and compares it with a given Job Description.

The application uses Python, Streamlit, LangChain, and Google Gemini to generate an AI-powered resume evaluation.

## Features

- Upload PDF resumes
- Extract resume text
- Identify candidate skills
- Identify education
- Identify work experience
- Accept Job Description
- Compare resume with Job Description
- Generate resume match score
- Identify candidate strengths
- Identify missing skills
- Provide improvement suggestions
- Generate final recommendation
- Handle invalid PDF files
- Handle empty inputs
- Handle missing API keys
- Handle API and network errors

## Technologies Used

- Python
- Streamlit
- LangChain
- Google Gemini
- PyPDF
- python-dotenv

## Project Structure

```text
AI Resume Screening System/
│
├── app.py
├── resume_parser.py
├── jd_matcher.py
├── prompts.py
├── requirements.txt
├── README.md
├── .env
├── .env.example
├── .gitignore
│
└── sample_resumes/