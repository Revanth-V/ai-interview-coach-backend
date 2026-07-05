from google.adk.agents import Agent
from app.agents.learning_planner.prompt import LEARNING_PLANNER_INSTRUCTION
from app.agents.learning_planner.models import LearningPlan
from app.config.settings import settings

def get_learning_planner_agent() -> Agent:
    """Factory function to instantiate and return the Learning Planner Agent.
    
    Using a factory function ensures a clean instance is created for each
    orchestration flow, preventing parent/child registration conflicts.
    """
    learning_planner_tools = []

    return Agent(
        name="learning_planner_agent",
        model=settings.LEARNING_PLANNER_MODEL_NAME,
        instruction=LEARNING_PLANNER_INSTRUCTION,
        description="Responsible for building a personalized LearningPlan with specific study milestones and practice resources.",
        tools=learning_planner_tools,
        output_schema=LearningPlan,
        output_key="learning_plan_output"  # Saves output to session state
    )
