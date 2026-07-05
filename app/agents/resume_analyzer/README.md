# Resume Analyzer Agent

## Responsibility
The **Resume Analyzer Agent** reviews the plain text of the candidate's resume to identify their relevant skills, strengths, weaknesses, and overall experience level compared to the requirements of the target role and company.

## I/O Contract
- **Input**: `UserProfile.resume_text`, `target_company`, `target_role`, `experience_level`
- **Output**: `ResumeAnalysis` (Pydantic schema containing skills, strengths, detected weaknesses, and recommendations)

## Integration Points
- Runs in the sequential multi-agent pipeline after the Planner Agent.
- Populates `session.state["resume_analysis"]` so that the Learning Roadmap Agent can use it to construct a tailored roadmap addressing specific weak areas found.
