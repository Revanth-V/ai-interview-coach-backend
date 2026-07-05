# Learning Planner Agent

## Responsibility
The **Learning Planner Agent** generates a personalized step-by-step learning itinerary (`LearningPlan`) based on the candidate's goals, existing skillset, weaknesses, and timeline. It provides direct, actionable learning objectives, resource recommendations, and practical exercises.

## I/O Contract
- **Input**: `UserProfile`, `resume_analysis` (from session state)
- **Output**: `LearningPlan` (Pydantic schema containing a list of chronological learning items)

## Integration Points
- Runs inside the Coordinator's multi-agent orchestration pipeline.
- Populates `session.state["learning_plan_output"]`, which can be returned to the client or used to guide mock interview question generation.
