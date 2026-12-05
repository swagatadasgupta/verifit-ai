
from unittest.mock import patch, Mock
from app.models.match_result import MatchResult
from app.services.orchestration_service import analyze_candidate


def test_analyze_candidate():

    # Arrange: Prepare simulated responses
    mock_resume = Mock()
    mock_job = Mock()

    mock_match = MatchResult(
        candidate_name="Alex Morgan",
        job_title="Software Engineer",
        overall_score=90.0,
        required_skills_score=100.0,
        preferred_skills_score=50.0,
        experience_score=100.0,
        skill_gaps=["Docker"]
    )

    recommendations = [
        "Improve Docker proficiency."
    ]

    module = "app.services.orchestration_service"

    with patch(f"{module}.parse_document") as parser, \
         patch(f"{module}.extract_resume") as resume_agent, \
         patch(f"{module}.analyze_job_description") as job_agent, \
         patch(f"{module}.match_candidate") as matcher, \
         patch(f"{module}.generate_recommendations") as advisor:

        parser.return_value = "Sample resume markdown"
        resume_agent.return_value = mock_resume
        job_agent.return_value = mock_job
        matcher.return_value = mock_match
        advisor.return_value = recommendations

        tracker = Mock()
        tracker.attach_mock(parser, "parser")
        tracker.attach_mock(resume_agent, "resume")
        tracker.attach_mock(job_agent, "job")
        tracker.attach_mock(matcher, "matcher")
        tracker.attach_mock(advisor, "advisor")

        # Act: Execute the real orchestration service
        result = analyze_candidate(
            "sample_resume.pdf",
            "Sample job description"
        )

        # Assert: Verify component interactions
        parser.assert_called_once_with("sample_resume.pdf")

        resume_agent.assert_called_once_with(
            "Sample resume markdown"
        )

        job_agent.assert_called_once_with(
            "Sample job description"
        )

        matcher.assert_called_once_with(
            mock_resume, mock_job
        )

        advisor.assert_called_once_with(mock_match)

        # Verify execution order
        assert [c[0] for c in tracker.mock_calls] == [
            "parser", "resume", "job", "matcher", "advisor"
        ]

        # Verify consolidated response
        assert result.overall_score == 90.0
        assert result.skill_gaps == ["Docker"]
        assert result.recommendations == recommendations
        assert mock_match.recommendations == []

import pytest


def test_missing_resume_file():

    module = "app.services.orchestration_service"

    with patch(f"{module}.parse_document") as parser, \
         patch(f"{module}.extract_resume") as resume_agent, \
         patch(f"{module}.analyze_job_description") as job_agent, \
         patch(f"{module}.match_candidate") as matcher, \
         patch(f"{module}.generate_recommendations") as advisor:

        # Arrange: Simulate a missing resume file
        parser.side_effect = FileNotFoundError(
            "Resume file not found"
        )

        # Act and Assert: Verify exception propagation
        with pytest.raises(
            FileNotFoundError,
            match="Resume file not found"
        ):
            analyze_candidate(
                "missing_resume.pdf",
                "Sample job description"
            )

        # Verify that downstream processing stops
        parser.assert_called_once_with("missing_resume.pdf")
        resume_agent.assert_not_called()
        job_agent.assert_not_called()
        matcher.assert_not_called()
        advisor.assert_not_called()
