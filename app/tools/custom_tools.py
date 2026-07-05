from google.adk.tools import ToolContext
from typing import Dict, Any

# Custom tools can be defined here and passed to Agents during construction.
# Remember:
# 1. Provide clear docstrings explaining arguments and return values (sent to the LLM).
# 2. Add type hints to all arguments.
# 3. Always return a JSON-serializable dictionary.
# 4. Do not include 'tool_context' in the docstring.

def fetch_company_interview_format(
    company_name: str,
    role: str,
    tool_context: ToolContext
) -> Dict[str, Any]:
    """Retrieves typical interview structure and focus areas for a company and role.

    Args:
        company_name: Name of the target company.
        role: Target role.

    Returns:
        Dict detailing typical rounds, key attributes evaluated, and formatting tips.
    """
    # Example: Access session state if needed
    user_id = tool_context.state.get("user_id", "anonymous")
    
    # TODO: Connect to an external knowledge database or scraper service.
    # Placeholder return format
    return {
        "status": "success",
        "company": company_name,
        "role": role,
        "rounds": [
            {"type": "Technical Screening", "focus": "Data Structures & Algorithms"},
            {"type": "System Design", "focus": "Scalability, Latency, Trade-offs"},
            {"type": "Behavioral", "focus": "Leadership principles, STAR method responses"}
        ]
    }
