from typing import AsyncGenerator, Any
from google.adk.agents import BaseAgent
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events import Event

from app.agents.planner.agent import get_planner_agent
from app.agents.resume_analyzer.agent import get_resume_analyzer_agent
from app.agents.learning_planner.agent import get_learning_planner_agent
from app.agents.mock_interview.agent import get_mock_interview_agent
from app.agents.evaluation.agent import get_evaluation_agent
from app.agents.feedback.agent import get_feedback_agent

class CoordinatorAgent(BaseAgent):
    """The root Coordinator Agent that orchestrates execution.
    
    This agent NEVER performs LLM reasoning. It runs the Planner Agent first,
    inspects the WorkflowPlan, and invokes only the required specialized agents.
    """
    planner_agent: Any = None
    resume_analyzer_agent: Any = None
    learning_planner_agent: Any = None
    mock_interview_agent: Any = None
    evaluation_agent: Any = None
    feedback_agent: Any = None

    def __init__(self, name: str = "coordinator_agent", **kwargs):
        super().__init__(
            name=name,
            planner_agent=get_planner_agent(),
            resume_analyzer_agent=get_resume_analyzer_agent(),
            learning_planner_agent=get_learning_planner_agent(),
            mock_interview_agent=get_mock_interview_agent(),
            evaluation_agent=get_evaluation_agent(),
            feedback_agent=get_feedback_agent(),
            **kwargs
        )

    async def _run_async_impl(
        self, ctx: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        # 1. Run the Planner Agent to determine the strategic workflow plan
        async for event in self.planner_agent.run_async(ctx):
            yield event

        # 2. Get the workflow plan from the session state
        plan = ctx.session.state.get("workflow_plan")
        if not plan:
            # Fallback default plan if the planner returned nothing
            required_agents = ["resume_analyzer", "learning_planner"]
        else:
            if hasattr(plan, "required_agents"):
                required_agents = plan.required_agents
            elif isinstance(plan, dict):
                required_agents = plan.get("required_agents", [])
            else:
                required_agents = []

        # 3. Map agent identifiers to sub-agent instances
        agent_map = {
            "resume_analyzer": self.resume_analyzer_agent,
            "learning_planner": self.learning_planner_agent,
            "mock_interview": self.mock_interview_agent,
            "evaluation": self.evaluation_agent,
            "feedback": self.feedback_agent,
        }

        # 4. Execute only the required specialized agents in order
        for agent_name in required_agents:
            if agent_name in agent_map:
                agent = agent_map[agent_name]
                async for event in agent.run_async(ctx):
                    yield event

def get_coordinator_agent() -> CoordinatorAgent:
    """Factory function for the Coordinator Agent."""
    return CoordinatorAgent()
