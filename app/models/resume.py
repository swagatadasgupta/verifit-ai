
from pydantic import BaseModel, Field


class Skill(BaseModel):
    name: str
    years_of_experience: float | None = Field(
        default=None, ge=0
    )


class Resume(BaseModel):
    candidate_name: str | None = None
    professional_summary: str | None = None
    skills: list[Skill] = Field(default_factory=list)
    total_years_of_experience: float | None = Field(
        default=None, ge=0
    )
    education: list[str] = Field(default_factory=list)
    professional_experience: list[str] = Field(
        default_factory=list
    )
