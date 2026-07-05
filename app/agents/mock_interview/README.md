# Mock Interview Agent

## Responsibility
The **Mock Interview Agent** simulates realistic interview sessions. It generates relevant behavioral, technical, and system design questions tailored to the candidate's target company and profile. It handles interactive turn-by-turn dialogue during interview simulations.

## I/O Contract
- **Input**: `UserProfile`, `resume_analysis` (from session state), `learning_plan_output` (from session state)
- **Output**: `InterviewQuestion` or interactive text response

## Integration Points
- Runs in the sequential multi-agent pipeline during mock interview sessions.
- Generates transcripts/results that are passed to the Evaluation Agent for scoring and feedback.
