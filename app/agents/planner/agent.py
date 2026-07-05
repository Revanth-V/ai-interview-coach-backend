from google.adk.agents import Agent
from app.agents.planner.prompt import PLANNER_INSTRUCTION
from app.agents.planner.models import WorkflowPlan
from app.config.settings import settings

def get_planner_agent() -> Agent:
    """Factory function to instantiate and return the Planner Agent.
    
    This agent decides which specialized agents need to run based on the user's request.
    """
    planner_tools = []

    return Agent(
        name="planner_agent",
        model=settings.PLANNER_MODEL_NAME,
        instruction=PLANNER_INSTRUCTION,
        description="Decides which specialized agents need to execute based on the candidate request.",
        tools=planner_tools,
        output_schema=WorkflowPlan,
        output_key="workflow_plan"  # Saves output to session state
    )
