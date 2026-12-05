
from app.models.resume import Resume
from app.models.job_description import JobDescription
from app.models.match_result import MatchResult


def normalize_skill(name: str) -> str:
    return name.strip().casefold()


def match_candidate(
    resume: Resume,
    job: JobDescription
) -> MatchResult:

    candidate_skills = {
        normalize_skill(skill.name): skill
        for skill in resume.skills
    }

    def evaluate_skills(requirements):
        matched = []
        missing = []

        for requirement in requirements:
            candidate_skill = candidate_skills.get(
                normalize_skill(requirement.name)
            )

            if candidate_skill is None:
                missing.append(requirement.name)
                continue

            required_years = requirement.years_of_experience
            actual_years = candidate_skill.years_of_experience

            if required_years is not None and (
                actual_years is None or
                actual_years < required_years
            ):
                missing.append(requirement.name)
            else:
                matched.append(requirement.name)

        score = (
            len(matched) / len(requirements) * 100
            if requirements else None
        )

        return matched, missing, score

    matched_required, missing_required, required_score = (
        evaluate_skills(job.required_skills)
    )

    matched_preferred, missing_preferred, preferred_score = (
        evaluate_skills(job.preferred_skills)
    )

    experience_score = None
    experience_gap = None

    required_years = job.minimum_years_of_experience
    actual_years = resume.total_years_of_experience

    if required_years is not None and actual_years is not None:
        experience_gap = max(0, required_years - actual_years)

        experience_score = (
            min(100, actual_years / required_years * 100)
            if required_years > 0 else 100
        )

    components = [
        (required_score, 0.60),
        (preferred_score, 0.20),
        (experience_score, 0.20)
    ]

    active_components = [
        (score, weight)
        for score, weight in components
        if score is not None
    ]

    total_weight = sum(
        weight for score, weight in active_components
    )

    overall_score = (
        sum(score * weight for score, weight in active_components)
        / total_weight
        if total_weight else 0
    )

    return MatchResult(
        candidate_name=resume.candidate_name,
        job_title=job.job_title,
        overall_score=round(overall_score, 2),
        required_skills_score=required_score,
        preferred_skills_score=preferred_score,
        experience_score=experience_score,
        matched_required_skills=matched_required,
        missing_required_skills=missing_required,
        matched_preferred_skills=matched_preferred,
        missing_preferred_skills=missing_preferred,
        experience_gap=experience_gap,
        skill_gaps=missing_required + missing_preferred
    )
