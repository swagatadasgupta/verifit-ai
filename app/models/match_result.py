
from pydantic import BaseModel, Field


class MatchResult(BaseModel):
    candidate_name: str | None = None
    job_title: str | None = None

    overall_score: float = Field(ge=0, le=100)
    required_skills_score: float | None = Field(default=None, ge=0, le=100)
    preferred_skills_score: float | None = Field(default=None, ge=0, le=100)
    experience_score: float | None = Field(default=None, ge=0, le=100)

    matched_required_skills: list[str] = Field(default_factory=list)
    missing_required_skills: list[str] = Field(default_factory=list)

    matched_preferred_skills: list[str] = Field(default_factory=list)
    missing_preferred_skills: list[str] = Field(default_factory=list)

    experience_gap: float | None = None
    skill_gaps: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
