# Planner Agent

## Responsibility
The **Planner Agent** is responsible for deciding which specialized agents need to execute based on the user's request. It does not perform system design or coding reasoning itself; it acts purely as a routing strategist.

## I/O Contract
- **Input**: User request/UserProfile (from session state or request context)
- **Output**: `WorkflowPlan` (Pydantic schema containing `required_agents` and `rationale`)

## Integration Points
- Invoked by the Coordinator Agent at the start of any conversation turn.
- Saves its decision under `session.state["workflow_plan"]`, which is read by the Coordinator to determine the next execution steps.
