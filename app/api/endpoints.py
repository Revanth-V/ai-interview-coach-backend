from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from typing import List, Optional
import json

from app.models.schemas import (
    UserProfile, RoadmapRequest, LearningPlan,
    InterviewSessionRequest, InterviewQuestion,
    InterviewResult, FeedbackReport
)
from app.services.agent_service import (
    generate_roadmap_flow, evaluate_interview_flow, simulate_interview_chat
)
from app.security.validators import validate_uploaded_file, detect_prompt_injection

router = APIRouter()

@router.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    """Checks the health and availability of the service and connected components."""
    # TODO: Perform health checks on third-party services like Gemini/Vertex API
    return {
        "status": "healthy",
        "timestamp": "2026-07-05T16:06:17Z",
        "service": "Adaptive Interview & Learning Coach API"
    }

@router.post("/generate-roadmap", response_model=LearningPlan, status_code=status.HTTP_200_OK)
async def generate_roadmap(request: RoadmapRequest):
    """Generates a personalized learning plan.
    
    Accepts candidate profile and optional resume analysis to yield 
    a tailored day-by-day/week-by-week plan.
    """
    # 1. Input security validation
    if detect_prompt_injection(request.user_profile.target_role) or \
       detect_prompt_injection(request.user_profile.target_company):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Potential prompt injection payload detected in input parameters."
        )

    try:
        # 2. Invoke the ADK multi-agent Coordinator flow
        learning_plan = await generate_roadmap_flow(request.user_profile)
        return learning_plan
    except Exception as e:
        # Fallback / Error Handling
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while generating your learning plan: {str(e)}"
        )

@router.post("/mock-interview", status_code=status.HTTP_200_OK)
async def mock_interview(
    session_id: str = Form(..., description="Unique interview session ID"),
    user_message: str = Form(..., description="User response or command")
):
    """Simulates a turn-based interactive mock interview.
    
    Accepts candidate response and returns a streaming textual response
    simulating the interviewer asking follow-ups or next questions.
    """
    # 1. Security Check
    if detect_prompt_injection(user_message):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Potential prompt injection payload detected in input parameters."
        )

    # 2. Stream response from Interviewer Agent
    async def response_streamer():
        async for chunk in simulate_interview_chat(session_id, user_message):
            yield chunk

    return StreamingResponse(response_streamer(), media_type="text/plain")

@router.post("/evaluate", response_model=FeedbackReport, status_code=status.HTTP_200_OK)
async def evaluate_interview(result: InterviewResult):
    """Evaluates a completed mock interview transcript and yields a FeedbackReport.
    
    Processes questions and answers to return a detailed report card, scores, 
    strengths, weaknesses, and actionable coaching tips.
    """
    try:
        feedback = await evaluate_interview_flow(result)
        return feedback
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while evaluating the transcript: {str(e)}"
        )

@router.post("/upload-resume", status_code=status.HTTP_202_ACCEPTED)
async def upload_resume(file: UploadFile = File(...)):
    """Uploads, validates, and parses a resume.
    
    Validates file sizes, MIME types, and runs a placeholder analysis.
    """
    # 1. Read file bytes
    file_bytes = await file.read()
    
    # 2. Validate using security utilities
    validate_uploaded_file(file_bytes, file.filename, file.content_type)
    
    # TODO: Integrate with a PDF parser service (e.g. PyPDF2) or Document AI
    # to extract text from resume and trigger Resume Analyzer agent.
    extracted_text = "Extracted resume content placeholder..."
    
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "status": "success",
        "extracted_text_snippet": extracted_text[:100] + "..."
    }
