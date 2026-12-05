
from unittest.mock import patch
from pathlib import Path
from fastapi.testclient import TestClient
from app.main import app
from app.models.match_result import MatchResult

client = TestClient(app)

API_URL = "/assessments/analyze"
MODULE = "app.api.assessments"


def test_successful_assessment():

    mock_result = MatchResult(
        candidate_name="Alex Morgan",
        job_title="Software Engineer",
        overall_score=90.0,
        required_skills_score=100.0,
        preferred_skills_score=50.0,
        experience_score=100.0,
        skill_gaps=["Docker"],
        recommendations=["Improve Docker proficiency."]
    )

    with patch(
        f"{MODULE}.analyze_candidate"
    ) as analyzer:

        def mock_analysis(path, description):
            assert Path(path).read_bytes() == b"Sample PDF"
            assert description == "Sample job description"
            return mock_result

        analyzer.side_effect = mock_analysis

        response = client.post(
            API_URL,
            files={
                "file": (
                    "resume.pdf",
                    b"Sample PDF",
                    "application/pdf"
                )
            },
            data={
                "job_description": "Sample job description"
            }
        )

        assert response.status_code == 200

        result = response.json()

        assert result["overall_score"] == 90.0
        assert result["candidate_name"] == "Alex Morgan"
        assert result["skill_gaps"] == ["Docker"]
        assert result["recommendations"] == [
            "Improve Docker proficiency."
        ]

        analyzer.assert_called_once()


def test_invalid_file_type():

    with patch(
        f"{MODULE}.analyze_candidate"
    ) as analyzer:

        response = client.post(
            API_URL,
            files={
                "file": (
                    "resume.txt",
                    b"Sample resume",
                    "text/plain"
                )
            },
            data={
                "job_description": "Sample job description"
            }
        )

        assert response.status_code == 400
        assert response.json()["detail"] == (
            "Only PDF files are supported"
        )

        analyzer.assert_not_called()


def test_blank_job_description():

    with patch(
        f"{MODULE}.analyze_candidate"
    ) as analyzer:

        response = client.post(
            API_URL,
            files={
                "file": (
                    "resume.pdf",
                    b"Sample PDF",
                    "application/pdf"
                )
            },
            data={"job_description": "   "}
        )

        assert response.status_code == 400
        assert response.json()["detail"] == (
            "Job description is required"
        )

        analyzer.assert_not_called()


def test_missing_job_description():

    with patch(
        f"{MODULE}.analyze_candidate"
    ) as analyzer:

        response = client.post(
            API_URL,
            files={
                "file": (
                    "resume.pdf",
                    b"Sample PDF",
                    "application/pdf"
                )
            }
        )

        assert response.status_code == 422
        analyzer.assert_not_called()
