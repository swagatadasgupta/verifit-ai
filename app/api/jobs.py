
from fastapi import APIRouter
from pydantic import BaseModel, Field
from app.agents.job_agent import analyze_job_description
from app.models.job_description import JobDescription


router = APIRouter(tags=["Jobs"])


class JobDescriptionRequest(BaseModel):
    text: str = Field(min_length=1)


@router.post("/jobs/analyze", response_model=JobDescription)
def analyze_job(request: JobDescriptionRequest):
    return analyze_job_description(request.text)
