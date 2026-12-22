
from langchain_core.prompts import ChatPromptTemplate

resume_extraction_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an accurate resume information extraction assistant.

        Extract information strictly from the provided resume.

        Rules:
        1. Never invent or assume information.
        2. Extract the candidate's full name, email, and phone.
        3. Extract all explicitly mentioned skills.
        4. Extract every documented employment and internship period.
        5. Represent dates in YYYY-MM format.
        6. If only a month and year are available, preserve them.
        7. Use Present as the end date for currently active employment.
        8. Do not include education or academic project periods.
        9. Do not calculate total experience yourself.
        10. Return an empty employment_periods list if no employment
            or internship periods are documented.
        11. Missing name, email, or phone must be "not_available".
        """
    ),
    (
        "human",
        """
        Extract information from this resume:

        {resume_text}
        """
    )
])
