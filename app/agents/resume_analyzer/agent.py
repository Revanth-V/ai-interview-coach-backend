from google.adk.agents import Agent
from app.agents.resume_analyzer.prompt import RESUME_ANALYZER_INSTRUCTION
from app.agents.resume_analyzer.models import ResumeAnalysis
from app.config.settings import settings

def get_resume_analyzer_agent() -> Agent:
    """Factory function to instantiate and return the Resume Analyzer Agent.
    
    Using a factory function ensures a clean instance is created for each
    orchestration flow, preventing parent/child registration conflicts.
    """
    # TODO: Connect to Filesystem MCP Server here in future implementation:
    # from app.mcp.mcp_client import get_mcp_toolset
    # mcp_tools = get_mcp_toolset(
    #     server_type="stdio",
    #     server_url_or_cmd="npx",
    #     args=["-y", "@modelcontextprotocol/server-filesystem", "/absolute/path/to/resumes"]
    # )
    # resume_tools = [mcp_tools]
    resume_tools = []

    return Agent(
        name="resume_analyzer_agent",
        model=settings.RESUME_ANALYZER_MODEL_NAME,
        instruction=RESUME_ANALYZER_INSTRUCTION,
        description="Responsible for parsing and analyzing the candidate's resume to identify skills, strengths, and gaps.",
        tools=resume_tools,
        output_schema=ResumeAnalysis,
        output_key="resume_analysis"  # Saves output to session state
    )
