from google.adk.agents import Agent
from app.agents.mock_interview.prompt import MOCK_INTERVIEW_INSTRUCTION
from app.config.settings import settings

def get_mock_interview_agent() -> Agent:
    """Factory function to instantiate and return the Mock Interview Agent.
    
    Using a factory function ensures a clean instance is created for each
    orchestration flow, preventing parent/child registration conflicts.
    """
    mock_interview_tools = []

    return Agent(
        name="mock_interview_agent",
        model=settings.MOCK_INTERVIEW_MODEL_NAME,
        instruction=MOCK_INTERVIEW_INSTRUCTION,
        description="Responsible for generating interview questions and simulating realistic mock interview sessions.",
        tools=mock_interview_tools,
        output_key="mock_interview_output"
    )
