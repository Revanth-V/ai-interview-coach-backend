import uuid
from datetime import datetime
from typing import AsyncGenerator
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from app.models.schemas import (
    UserProfile, LearningPlan, LearningPlanItem,
    InterviewResult, EvaluationResult, QuestionEvaluation,
    FeedbackReport, WorkflowPlan
)
from app.agents.coordinator.agent import get_coordinator_agent
from app.agents.mock_interview.agent import get_mock_interview_agent

# Global session service for the application (in-memory for prototype dev)
session_service = InMemorySessionService()

async def generate_roadmap_flow(profile: UserProfile) -> LearningPlan:
    """Executes the learning plan generation flow.
    
    This flows through the CoordinatorAgent which routes to the PlannerAgent,
    and then invokes ResumeAnalyzerAgent and LearningPlannerAgent.
    """
    session_id = f"plan_{uuid.uuid4()}"
    user_id = "default_user"
    app_name = "app"

    # 1. Create the session in the session service
    await session_service.create_session(app_name=app_name, user_id=user_id, session_id=session_id)

    # 2. Get the Coordinator Agent
    coordinator = get_coordinator_agent()

    # 3. Initialize the runner
    runner = Runner(agent=coordinator, app_name=app_name, session_service=session_service)

    # 4. Prepare user details in session state
    session = await session_service.get_session(app_name=app_name, user_id=user_id, session_id=session_id)
    session.state["user_profile"] = profile.model_dump()
    
    # 5. Populate initial planner mock output in state so the custom agent routing works in local dev
    session.state["workflow_plan"] = {
        "required_agents": ["resume_analyzer", "learning_planner"],
        "rationale": "Analyze candidate experience gaps and generate a structured study curriculum."
    }
    
    prompt_text = (
        f"Generate a customized learning plan for a target role of '{profile.target_role}' "
        f"at '{profile.target_company}' with '{profile.experience_level}' experience level."
    )
    
    plan_out = None
    try:
        # Run the coordinator flow
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session_id,
            new_message=types.Content(role="user", parts=[types.Part.from_text(text=prompt_text)])
        ):
            pass

        # Retrieve output
        updated_session = await session_service.get_session(app_name=app_name, user_id=user_id, session_id=session_id)
        plan_out = updated_session.state.get("learning_plan_output")
    except Exception as e:
        import logging
        logging.getLogger(__name__).warning(
            f"ADK Runner call failed (possibly due to API credentials/network): {e}. "
            "Using fallback mock data."
        )

    if plan_out:
        raw_items = plan_out.get("items", []) if isinstance(plan_out, dict) else getattr(plan_out, "items", [])
        items = []
        for item in raw_items:
            if isinstance(item, dict):
                items.append(
                    LearningPlanItem(
                        day_or_week=item.get("day_or_week"),
                        topic=item.get("topic"),
                        description=item.get("description"),
                        suggested_resources=item.get("suggested_resources", []),
                        practice_exercises=item.get("practice_exercises", [])
                    )
                )
            else:
                items.append(item)
        return LearningPlan(
            plan_id=session_id,
            items=items,
            created_at=datetime.utcnow()
        )
    
    # Fallback/Dummy response if LLM was skipped or returned empty
    return LearningPlan(
        plan_id=session_id,
        items=[
            LearningPlanItem(
                day_or_week="Week 1",
                topic="System Design Basics",
                description="Study load balancers, caching, and database scaling.",
                suggested_resources=["https://example.com/sys-design-basics"],
                practice_exercises=["Design a URL shortener"]
            )
        ],
        created_at=datetime.utcnow()
    )

async def evaluate_interview_flow(result: InterviewResult) -> FeedbackReport:
    """Executes the evaluation and feedback flow.
    
    This flows through the Coordinator Agent which routes to the Planner Agent,
    and then invokes EvaluationAgent and FeedbackAgent.
    """
    session_id = f"eval_{uuid.uuid4()}"
    user_id = "default_user"
    app_name = "app"

    await session_service.create_session(app_name=app_name, user_id=user_id, session_id=session_id)
    
    coordinator = get_coordinator_agent()
    runner = Runner(agent=coordinator, app_name=app_name, session_service=session_service)

    session = await session_service.get_session(app_name=app_name, user_id=user_id, session_id=session_id)
    session.state["interview_result"] = result.model_dump()
    
    # Pre-populate workflow plan for evaluation flow
    session.state["workflow_plan"] = {
        "required_agents": ["evaluation", "feedback"],
        "rationale": "Grade the candidate mock interview transcript and synthesize it into a coaching feedback report."
    }

    prompt_text = "Evaluate this mock interview transcript and generate a feedback report."

    feedback_out = None
    try:
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session_id,
            new_message=types.Content(role="user", parts=[types.Part.from_text(text=prompt_text)])
        ):
            pass

        # Retrieve output from feedback agent
        updated_session = await session_service.get_session(app_name=app_name, user_id=user_id, session_id=session_id)
        feedback_out = updated_session.state.get("feedback_output")
    except Exception as e:
        import logging
        logging.getLogger(__name__).warning(
            f"ADK Runner call failed (possibly due to API credentials/network): {e}. "
            "Using fallback mock data."
        )

    if feedback_out:
        if isinstance(feedback_out, dict):
            return FeedbackReport(
                report_id=session_id,
                strengths=feedback_out.get("strengths", []),
                weaknesses=feedback_out.get("weaknesses", []),
                actionable_tips=feedback_out.get("actionable_tips", []),
                resources=feedback_out.get("resources", []),
                generated_at=datetime.utcnow()
            )
        return feedback_out

    # Fallback/Dummy response
    return FeedbackReport(
        report_id=session_id,
        strengths=["Structured answer using STAR method"],
        weaknesses=["Could elaborate more on scaling challenges"],
        actionable_tips=["Practice whiteboard coding daily", "Incorporate latency numbers in design trade-offs"],
        resources=["https://example.com/system-design-rubrics"],
        generated_at=datetime.utcnow()
    )

async def simulate_interview_chat(session_id: str, message: str) -> AsyncGenerator[str, None]:
    """Simulates a turn-based mock interview conversation.
    
    Streams the response back to the client.
    """
    user_id = "default_user"
    app_name = "app"

    try:
        await session_service.get_session(app_name=app_name, user_id=user_id, session_id=session_id)
    except Exception:
        await session_service.create_session(app_name=app_name, user_id=user_id, session_id=session_id)

    interviewer = get_mock_interview_agent()
    runner = Runner(agent=interviewer, app_name=app_name, session_service=session_service)

    # Run the interactive agent and yield token streams
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=types.Content(role="user", parts=[types.Part.from_text(text=message)])
    ):
        if event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    yield part.text
