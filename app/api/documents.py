
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.document_service import parse_document
from app.agents.resume_agent import extract_resume
from app.models.resume import Resume
from tempfile import TemporaryDirectory
from pathlib import Path
import shutil

router = APIRouter(tags=["Documents"])


@router.post("/documents/parse")
def parse_uploaded_document(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    with TemporaryDirectory() as temp_dir:
        file_path = Path(temp_dir) / "upload.pdf"

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        markdown = parse_document(str(file_path))

    return {
        "filename": file.filename,
        "content": markdown
    }


@router.post("/documents/extract", response_model=Resume)
def extract_uploaded_resume(file: UploadFile = File(...)):
    parsed_document = parse_uploaded_document(file)

    markdown = parsed_document["content"]

    resume = extract_resume(markdown)

    return resume

