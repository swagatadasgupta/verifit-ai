
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from tempfile import TemporaryDirectory
from pathlib import Path
import shutil

from app.services.orchestration_service import analyze_candidate
from app.models.match_result import MatchResult


router = APIRouter(tags=["Assessments"])


@router.post("/assessments/analyze", response_model=MatchResult)
def analyze_assessment(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description is required"
        )

    with TemporaryDirectory() as temp_dir:
        file_path = Path(temp_dir) / "resume.pdf"

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return analyze_candidate(
            str(file_path),
            job_description
        )
