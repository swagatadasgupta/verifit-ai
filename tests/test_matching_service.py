
from types import SimpleNamespace
from app.services.matching_service import match_candidate


def test_candidate_match_score():
    # Arrange: Prepare sample candidate data
    resume = SimpleNamespace(
        candidate_name="Alex Morgan",
        total_years_of_experience=5,
        skills=[
            SimpleNamespace(
                name="Python",
                years_of_experience=3
            ),
            SimpleNamespace(
                name="REST APIs",
                years_of_experience=5
            ),
            SimpleNamespace(
                name="Azure",
                years_of_experience=4
            )
        ]
    )

    # Arrange: Prepare sample job requirements
    job = SimpleNamespace(
        job_title="Software Engineer",
        minimum_years_of_experience=4,
        required_skills=[
            SimpleNamespace(
                name="Python",
                years_of_experience=None
            ),
            SimpleNamespace(
                name="REST APIs",
                years_of_experience=None
            )
        ],
        preferred_skills=[
            SimpleNamespace(
                name="Azure",
                years_of_experience=None
            ),
            SimpleNamespace(
                name="Docker",
                years_of_experience=None
            )
        ]
    )

    # Act: Execute the matching engine
    result = match_candidate(resume, job)

    # Assert: Verify the results
    assert result.overall_score == 90.0
    assert result.required_skills_score == 100.0
    assert result.preferred_skills_score == 50.0
    assert result.experience_score == 100.0
    assert result.experience_gap == 0
    assert result.skill_gaps == ["Docker"]
    assert result.missing_required_skills == []

def make_skill(name, years=None):
    return SimpleNamespace(
        name=name,
        years_of_experience=years
    )


def make_resume(skills, years=5):
    return SimpleNamespace(
        candidate_name="Alex Morgan",
        total_years_of_experience=years,
        skills=[make_skill(s) for s in skills]
    )


def make_job(required, preferred, years=4):
    return SimpleNamespace(
        job_title="Software Engineer",
        minimum_years_of_experience=years,
        required_skills=[make_skill(s) for s in required],
        preferred_skills=[make_skill(s) for s in preferred]
    )


def test_perfect_match():
    resume = make_resume(
        ["Python", "REST APIs", "Azure", "Docker"]
    )
    job = make_job(
        ["Python", "REST APIs"],
        ["Azure", "Docker"]
    )

    result = match_candidate(resume, job)

    assert result.overall_score == 100.0
    assert result.skill_gaps == []


def test_missing_required_skill():
    resume = make_resume(["Python", "Azure"])
    job = make_job(
        ["Python", "REST APIs"],
        ["Azure"]
    )

    result = match_candidate(resume, job)

    assert result.overall_score == 70.0
    assert result.required_skills_score == 50.0
    assert result.missing_required_skills == ["REST APIs"]


def test_insufficient_experience():
    resume = make_resume(
        ["Python", "Azure"], years=2
    )
    job = make_job(
        ["Python"], ["Azure"], years=4
    )

    result = match_candidate(resume, job)

    assert result.overall_score == 90.0
    assert result.experience_score == 50.0
    assert result.experience_gap == 2


def test_case_insensitive_matching():
    resume = make_resume(["python", "AZURE"])
    job = make_job(["Python"], ["Azure"])

    result = match_candidate(resume, job)

    assert result.overall_score == 100.0
    assert result.skill_gaps == []


def test_empty_requirements():
    resume = make_resume(["Python"])
    job = make_job([], [], years=None)

    result = match_candidate(resume, job)

    assert result.overall_score == 0.0
    assert result.required_skills_score is None
    assert result.preferred_skills_score is None
    assert result.experience_score is None


def test_missing_candidate_name_and_job_title():
    # Arrange
    resume = make_resume(["Python", "Azure"])
    job = make_job(["Python"], ["Azure"])

    resume.candidate_name = None
    job.job_title = None

    # Act
    result = match_candidate(resume, job)

    # Assert
    assert result.candidate_name is None
    assert result.job_title is None
    assert result.overall_score == 100.0
    assert result.skill_gaps == []
