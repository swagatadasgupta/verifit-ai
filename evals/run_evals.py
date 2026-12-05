
import json
from pathlib import Path

from app.agents.resume_agent import extract_resume
from app.agents.job_agent import analyze_job_description
from app.services.matching_service import match_candidate


def normalize_skills(skills):
    return {skill.strip().casefold() for skill in skills}


def run_evaluations():
    cases_path = Path(__file__).parent / "cases.json"

    with cases_path.open(encoding="utf-8") as file:
        cases = json.load(file)

    total_checks = 0
    passed_checks = 0

    for case in cases:
        print(f"\nEvaluating: {case['name']}")
        print("-" * 60)

        expected = case["expected"]

        
        resume = extract_resume(case["resume_text"])
        job = analyze_job_description(case["job_description"])

        match = match_candidate(resume, job)


        actual = {
            "resume_skills": [
                skill.name for skill in resume.skills
            ],
            "candidate_years_of_experience":
                resume.total_years_of_experience,
            "required_skills": [
                skill.name for skill in job.required_skills
            ],
            "preferred_skills": [
                skill.name for skill in job.preferred_skills
            ],
            "minimum_years_of_experience":
                job.minimum_years_of_experience,
            "missing_required_skills":
                match.missing_required_skills,
            "missing_preferred_skills":
                match.missing_preferred_skills,
            "expected_match_score":
                match.overall_score
        }

        for field, expected_value in expected.items():
            actual_value = actual[field]

            if isinstance(expected_value, list):
                passed = (
                    normalize_skills(actual_value)
                    == normalize_skills(expected_value)
                )
            else:
                passed = actual_value == expected_value

            total_checks += 1

            if passed:
                passed_checks += 1

            status = "PASS" if passed else "FAIL"

            print(f"[{status}] {field}")
            print(f"  Expected: {expected_value}")
            print(f"  Actual:   {actual_value}")

    print("\n" + "=" * 60)
    print("AI EVALUATION SUMMARY")
    print(f"Total checks: {total_checks}")
    print(f"Passed: {passed_checks}")
    print(f"Failed: {total_checks - passed_checks}")

    accuracy = (
        passed_checks / total_checks * 100
        if total_checks else 0
    )

    print(f"Check pass rate: {accuracy:.2f}%")

    return total_checks > 0 and passed_checks == total_checks


if __name__ == "__main__":
    raise SystemExit(0 if run_evaluations() else 1)
