import os
from datetime import date

import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.schemas import ResumeInfo
from app.prompts import resume_extraction_prompt

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
    except Exception:
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Configure it in .env "
            "or Streamlit Cloud Secrets."
        )

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key
)

structured_llm = llm.with_structured_output(
    ResumeInfo,
    method="json_schema"
)

resume_chain = resume_extraction_prompt | structured_llm


def calculate_experience(periods) -> float | str:
    total_months = 0

    for period in periods:
        start_year, start_month = map(
            int, period.start_date.split("-")
        )

        if period.end_date.lower() == "present":
            end_year = date.today().year
            end_month = date.today().month
        else:
            end_year, end_month = map(
                int, period.end_date.split("-")
            )

        if (end_year, end_month) < (start_year, start_month):
            continue

        months = (
            (end_year - start_year) * 12
            + (end_month - start_month)
            + 1
        )

        total_months += months

    if total_months == 0:
        return "not_available"

    return round(total_months / 12, 2)


def analyze_resume(resume_text: str) -> dict:
    result = resume_chain.invoke({
        "resume_text": resume_text
    })

    return {
        "name": result.name,
        "email": result.email,
        "phone": result.phone,
        "skills": result.skills,
        "total_experience_years": calculate_experience(
            result.employment_periods
        )
    }