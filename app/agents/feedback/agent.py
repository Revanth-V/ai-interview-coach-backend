from google.adk.agents import Agent
from app.agents.feedback.prompt import FEEDBACK_INSTRUCTION
from app.agents.feedback.models import FeedbackReport
from app.config.settings import settings

def get_feedback_agent() -> Agent:
    """Factory function to instantiate and return the Feedback Agent.
    
    Using a factory function ensures a clean instance is created for each
    orchestration flow, preventing parent/child registration conflicts.
    """
    feedback_tools = []

    return Agent(
        name="feedback_agent",
        model=settings.FEEDBACK_MODEL_NAME,
        instruction=FEEDBACK_INSTRUCTION,
        description="Synthesizes evaluation results and generates a cohesive candidate feedback report card with actionable tips.",
        tools=feedback_tools,
        output_schema=FeedbackReport,
        output_key="feedback_output"  # Saves output to session state
    )
