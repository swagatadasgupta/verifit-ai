
from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.documents import router as document_router
from app.api.jobs import router as jobs_router
from app.api.assessments import router as assessments_router

app = FastAPI(
    title="VeriFit AI",
    version="0.1.0"
)

app.include_router(health_router)
app.include_router(document_router)
app.include_router(jobs_router)
app.include_router(assessments_router)
