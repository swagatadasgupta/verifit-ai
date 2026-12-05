from pydantic import BaseModel, Field


class SkillRequirement(BaseModel):
    name: str
    years_of_experience: int | None = None


class JobDescription(BaseModel):
    job_title: str
    required_skills: list[SkillRequirement] = Field(default_factory=list)
    preferred_skills: list[SkillRequirement] = Field(default_factory=list)
    minimum_years_of_experience: int | None = None
    education_requirements: list[str] = Field(default_factory=list)
    responsibilities: list[str] = Field(default_factory=list)