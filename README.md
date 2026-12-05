# VeriFit AI

An AI-powered résumé and job assessment platform that
combines specialized AI agents with deterministic
business logic to evaluate candidate-role alignment
and generate actionable recommendations.

## Project Overview

VeriFit AI analyzes a candidate's résumé against a
target job description and provides:

- Overall compatibility score
- Required and preferred skill matching
- Experience assessment
- Skill gap identification
- AI-generated recommendations
- Professional development insights

## System Architecture

```mermaid
flowchart TD
    A[Streamlit Dashboard] --> B[FastAPI REST API]
    B --> C[Orchestration Service]
    C --> D[Docling Document Parser]
    D --> E[Resume Extraction Agent]
    E --> F[Job Analysis Agent]
    F --> G[Deterministic Matching Engine]
    G --> H[Recommendation Agent]
    H --> I[Structured Assessment Result]
    I --> A
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Frontend | Streamlit |
| Backend | FastAPI |
| Application Server | Uvicorn |
| AI Framework | Pydantic AI |
| AI Model | OpenAI GPT-4.1 mini |
| Document Processing | Docling |
| Data Validation | Pydantic |
| Automated Testing | Pytest |
| Mocking | unittest.mock |
| Version Control | Git and GitHub |

## AI Agent Architecture

### Resume Extraction Agent

Extracts structured candidate information from
parsed résumé content, including technical skills
and professional experience.

### Job Analysis Agent

Identifies required skills, preferred skills and
experience expectations from job descriptions.

### Recommendation Agent

Generates actionable recommendations based on
assessment results and identified skill gaps.

## Deterministic Matching Engine

VeriFit AI separates AI-driven interpretation from
deterministic scoring to improve transparency,
testability and consistency.

### Scoring Methodology

| Assessment Component | Default Weight |
|---|---:|
| Required Skills | 60% |
| Preferred Skills | 20% |
| Experience | 20% |

    Overall Score =
        (Required Skills Score × 0.60)
      + (Preferred Skills Score × 0.20)
      + (Experience Score × 0.20)

Weights are normalized when an assessment component
is not applicable.

The matching engine supports:

- Case-insensitive skill comparison
- Required and preferred skill matching
- Skill-specific experience requirements
- Overall experience assessment
- Missing skill identification
- Experience gap calculation

The recommendation agent does not modify the
deterministically calculated score.

## Key Architectural Decisions

### Separation of Concerns

AI agents, business logic, API endpoints and
presentation components are independently organized.

### Hybrid AI Architecture

AI agents interpret unstructured information and
generate recommendations. Deterministic business
rules calculate compatibility scores.

### Structured AI Outputs

Pydantic models provide strongly typed data contracts
between application components.

### Centralized Orchestration

A dedicated orchestration service coordinates the
end-to-end assessment workflow.

### Stateless API

Assessment requests do not require persistent
application session state. Uploaded documents are
processed using temporary storage.

### Testability

Application components are designed to support
independent testing and dependency mocking.

## Project Structure

    verifit-ai/
    ├── app/
    │   ├── agents/
    │   ├── api/
    │   ├── core/
    │   ├── models/
    │   ├── services/
    │   └── main.py
    ├── frontend/
    │   └── dashboard.py
    ├── tests/
    │   ├── test_matching_service.py
    │   ├── test_orchestration_service.py
    │   └── test_assessments_api.py
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Getting Started

### Prerequisites

- Python 3.12
- Git
- OpenAI API key

### Create Virtual Environment

```powershell
python -m venv .venv
```

### Activate Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

Ensure the environment variables are loaded before
invoking the AI agents.

Never commit API keys or environment secrets to
source control.

## Running the Application

### Start the Backend

```powershell
python -m uvicorn app.main:app --reload
```

Backend URL:

http://localhost:8000

Swagger API documentation:

http://localhost:8000/docs

### Start the Frontend

Open a separate terminal and activate the virtual
environment.

```powershell
python -m streamlit run frontend/dashboard.py
```

Dashboard URL:

http://localhost:8501

## REST API

### Candidate Assessment

    POST /assessments/analyze

Content type:

    multipart/form-data

| Parameter | Type | Description |
|---|---|---|
| file | PDF | Candidate résumé |
| job_description | String | Target job description |

The API returns a structured assessment containing
compatibility scores, matched skills, missing skills,
experience gaps and recommendations.

## Example Assessment

| Metric | Score |
|---|---:|
| Overall Compatibility | 90% |
| Required Skills | 100% |
| Preferred Skills | 50% |
| Experience | 100% |

Identified skill gap:

- Docker

Example recommendation:

- Improve Docker proficiency through hands-on
  containerization projects.

## Automated Testing

| Test Suite | Tests |
|---|---:|
| Matching Service | 6 |
| Orchestration Service | 2 |
| Assessment API | 4 |
| Total | 12 |

Current test status: 12 passed.

Run the automated test suite:

```powershell
python -m pytest -v
```

Test coverage includes:

- Perfect candidate-role matching
- Missing required skills
- Insufficient experience
- Case-insensitive skill matching
- Empty job requirements
- Orchestration workflow validation
- Document processing failure handling
- API request validation
- Successful assessment responses
- Invalid file type handling
- Missing and blank job descriptions

External AI dependencies are mocked in automated
tests to improve reliability and avoid unnecessary
API costs.

## Current Limitations

- AI extraction accuracy depends on the underlying
  language model.
- Skill matching currently uses normalized exact
  string comparisons.
- Scoring weights are heuristic and have not been
  independently validated.
- Educational qualifications are not currently
  included in the deterministic score.
- Automated tests do not establish real-world
  AI extraction accuracy.
- Production-grade security, resilience and
  observability are not yet implemented.
- Clean-environment dependency installation has
  not yet been independently verified.

The application is intended as a decision-support
prototype, not an automated hiring decision system.

## AI Evaluation and Reliability

VeriFit AI includes an automated evaluation framework
to assess the reliability of its AI-powered extraction
agents and deterministic matching engine.

### Evaluation Coverage

- Resume skill extraction
- Job requirement extraction
- Required versus preferred skill classification
- Experience requirement extraction
- Skill gap identification
- Match score validation
- Missing information handling
- Prompt injection resistance

### Current Test Results

| Test category | Result |
|---|---|
| Automated tests | 13/13 passed |
| AI evaluation scenarios | 7 |
| AI evaluation checks | 56 |
| Initial expanded evaluation | 54/56 passed |
| Latest evaluation | 56/56 passed |

### Engineering Improvements

- Graceful handling of missing candidate names and job titles.
- Regression testing for incomplete candidate information.
- Structured evaluation using synthetic test data.
- Separation of AI extraction from deterministic scoring.

### Running the Tests

Automated tests:

```bash
python -m pytest -q
```

AI evaluation suite:

```bash
python -m evals.run_evals
```

The AI evaluation suite uses live LLM calls and
requires valid API credentials.

### Known Limitations

- LLM outputs may vary between executions.
- An intermittent skill-matching discrepancy was
  observed during evaluation and requires further
  investigation.
- Evaluation coverage is currently limited to seven
  synthetic scenarios.
- Evaluation pass rates do not represent overall
  production accuracy.

Future improvements will include broader evaluation
datasets, skill-specific experience validation,
semantic skill matching and production monitoring.

## Future Enhancements

- React-based frontend
- Centralized application configuration
- Parallel execution of independent AI agents
- Semantic skill matching
- Configurable scoring weights
- AI evaluation framework
- Retry and timeout policies
- Structured logging and distributed tracing
- Authentication and authorization
- API rate limiting
- Docker containerization
- CI/CD integration
- Azure cloud deployment
- Token usage and cost monitoring

## Project Status

Functional prototype with:

- End-to-end assessment workflow
- Three specialized AI agents
- Deterministic scoring engine
- REST API integration
- Interactive frontend
- Twelve passing automated tests

## Author

Swagata Dasgupta

GitHub: https://github.com/swagatadasgupta