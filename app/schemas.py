
from pydantic import BaseModel, Field


class EmploymentPeriod(BaseModel):
    start_date: str = Field(
        description="Employment start date in YYYY-MM format"
    )
    end_date: str = Field(
        description="Employment end date in YYYY-MM format, or Present"
    )


class ResumeInfo(BaseModel):
    name: str = Field(description="Candidate's full name")
    email: str = Field(description="Candidate's email address")
    phone: str = Field(description="Candidate's phone number")
    skills: list[str] = Field(description="Explicitly mentioned skills")
    employment_periods: list[EmploymentPeriod] = Field(
        description="Documented employment and internship periods. "
                    "Return an empty list if none are mentioned."
    )
