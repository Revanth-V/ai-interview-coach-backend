# Coordinator Agent

## Responsibility
The **Coordinator Agent** is the root orchestrator of the multi-agent system. It is implemented programmatically as a custom `BaseAgent` subclass and **never** performs LLM reasoning.

Instead, the Coordinator Agent:
1. Receives the user request.
2. Invokes the **Planner Agent** to obtain a structured `WorkflowPlan`.
3. Reads the planned list of `required_agents` from the session state.
4. Programmatically runs the required specialized agents in sequence.
5. Returns the consolidated response.

## Sub-agents
- Planner Agent
- Resume Analyzer Agent
- Learning Planner Agent
- Mock Interview Agent
- Evaluation Agent
- Feedback Agent

## Integration Points
- This is the main entry point invoked by the FastAPI service layer to orchestrate the preparation workflows.
