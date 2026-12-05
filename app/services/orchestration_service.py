
from app.agents.resume_agent import extract_resume
from app.agents.job_agent import analyze_job_description
from app.agents.recommendation_agent import generate_recommendations
from app.services.document_service import parse_document
from app.services.matching_service import match_candidate
from app.models.match_result import MatchResult


def analyze_candidate(
    resume_path: str,
    job_description: str
) -> MatchResult:

    # Step 1: Parse the resume document
    markdown = parse_document(resume_path)

    # Step 2: Extract structured resume information
    resume = extract_resume(markdown)

    # Step 3: Analyze the job description
    job = analyze_job_description(job_description)

    # Step 4: Calculate the deterministic match score
    match_result = match_candidate(resume, job)

    # Step 5: Generate AI-powered recommendations
    recommendations = generate_recommendations(match_result)

    # Step 6: Return the consolidated result
    return match_result.model_copy(
        update={"recommendations": recommendations}
    )
