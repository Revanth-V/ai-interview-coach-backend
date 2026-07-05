from google.adk.agents import Agent
from app.agents.evaluation.prompt import EVALUATION_INSTRUCTION
from app.agents.evaluation.models import EvaluationResult
from app.config.settings import settings

def get_evaluation_agent() -> Agent:
    """Factory function to instantiate and return the Evaluation Agent.
    
    Using a factory function ensures a clean instance is created for each
    orchestration flow, preventing parent/child registration conflicts.
    """
    evaluation_tools = []

    return Agent(
        name="evaluation_agent",
        model=settings.EVALUATION_MODEL_NAME,
        instruction=EVALUATION_INSTRUCTION,
        description="Responsible for grading mock interview transcripts and providing structured feedback and scores.",
        tools=evaluation_tools,
        output_schema=EvaluationResult,
        output_key="evaluation_output"  # Saves output to session state
    )
