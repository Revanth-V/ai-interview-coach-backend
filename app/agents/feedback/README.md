# Feedback Agent

## Responsibility
The **Feedback Agent** synthesizes the scores, strengths, and weaknesses from the Evaluation Agent. It produces a comprehensive and polished `FeedbackReport` featuring actionable prep strategies, prioritization tips, and specific resource links.

## I/O Contract
- **Input**: `EvaluationResult` (from session state)
- **Output**: `FeedbackReport` (Pydantic schema containing consolidated coach analysis and recommended tips)

## Integration Points
- Runs in the sequential multi-agent pipeline after the Evaluation Agent has scored the candidate.
- Populates `session.state["feedback_output"]` which serves as the final candidate report card returned to the client.
