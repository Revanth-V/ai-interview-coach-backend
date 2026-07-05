# Evaluation Agent

## Responsibility
The **Evaluation Agent** analyzes complete mock interview session transcripts. It scores the candidate's performance per question, compiles strengths/weaknesses, suggests perfect answer formats, and outlines overall actionable feedback for preparation.

## I/O Contract
- **Input**: `InterviewResult` (turns containing Q&As)
- **Output**: `EvaluationResult` (Pydantic schema containing detailed scores and feedback)

## Integration Points
- Runs in the sequential multi-agent pipeline after the Mock Interview Agent is complete.
- Populates `session.state["evaluation_output"]` which is returned as the final endpoint response or passed to the Feedback Agent.
