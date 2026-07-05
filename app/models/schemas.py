from datetime import datetime
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class UserProfile(BaseModel):
    """Represents a candidate's profile, goals, and constraints."""
    target_company: str = Field(..., description="Target company, e.g., 'Google', 'Meta'")
    target_role: str = Field(..., description="Target job role, e.g., 'Senior Software Engineer'")
    experience_level: str = Field(..., description="Experience level, e.g., 'Entry', 'Mid', 'Senior'")
    days_available: int = Field(..., ge=1, description="Number of days available for preparation")
    weak_topics: List[str] = Field(default_factory=list, description="Self-identified weak topics")
    resume_text: Optional[str] = Field(None, description="Extracted plain text from the candidate's resume")

class ResumeAnalysis(BaseModel):
    """Structured analysis output from the Resume Analyzer agent."""
    skills: List[str] = Field(default_factory=list, description="Extracted skills and technologies")
    experience_years: float = Field(0.0, description="Estimated years of relevant experience")
    detected_weaknesses: List[str] = Field(default_factory=list, description="Identified skill gaps or weaknesses")
    strengths: List[str] = Field(default_factory=list, description="Key candidate strengths identified from resume")
    recommendations: List[str] = Field(default_factory=list, description="Recommended areas of focus based on resume vs target role")

class RoadmapRequest(BaseModel):
    """Request payload to generate a personalized learning roadmap."""
    user_profile: UserProfile = Field(..., description="User's profile and preferences")
    resume_analysis: Optional[ResumeAnalysis] = Field(None, description="Pre-computed resume analysis if available")

class RoadmapItem(BaseModel):
    """Individual item or milestone in a roadmap."""
    day_or_week: str = Field(..., description="Time frame, e.g., 'Week 1', 'Day 3'")
    topic: str = Field(..., description="Focus topic or module name")
    description: str = Field(..., description="What to learn and focus on")
    suggested_resources: List[str] = Field(default_factory=list, description="List of learning links or materials")
    practice_exercises: List[str] = Field(default_factory=list, description="Suggested exercises or projects")

class RoadmapResponse(BaseModel):
    """The generated roadmap response returned to the user."""
    roadmap_id: str = Field(..., description="Unique identifier for this roadmap")
    items: List[RoadmapItem] = Field(..., description="Chronological learning steps")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Creation timestamp")

class InterviewQuestion(BaseModel):
    """A generated interview question designed for the candidate."""
    question_id: str = Field(..., description="Unique identifier for the question")
    question_text: str = Field(..., description="The actual question text")
    question_type: str = Field(..., description="Type: 'behavioral', 'technical', 'system_design', or 'coding'")
    difficulty: str = Field(..., description="Difficulty level, e.g., 'Easy', 'Medium', 'Hard'")
    expected_topics: List[str] = Field(default_factory=list, description="Key elements or concepts expected in the response")

class InterviewSessionRequest(BaseModel):
    """Request payload to start or continue a mock interview."""
    user_profile: UserProfile = Field(..., description="User profile")
    roadmap_id: Optional[str] = Field(None, description="Associated learning roadmap ID")
    questions_count: int = Field(5, description="Number of questions to ask")

class QuestionAnswerTurn(BaseModel):
    """A single question and candidate response turn in a transcript."""
    question_id: str = Field(..., description="Reference question ID")
    question_text: str = Field(..., description="The question text asked")
    user_answer: str = Field(..., description="The user's response")

class InterviewResult(BaseModel):
    """The complete transcripts and basic outcome of a mock interview session."""
    interview_id: str = Field(..., description="Unique identifier for this interview session")
    turns: List[QuestionAnswerTurn] = Field(..., description="Sequence of question and answer turns")
    duration_minutes: Optional[float] = Field(None, description="Time taken to complete the interview")

class QuestionEvaluation(BaseModel):
    """Detailed score and feedback for a single answer."""
    question_id: str = Field(..., description="Reference question ID")
    score: int = Field(..., ge=1, le=10, description="Score from 1 to 10")
    strengths: List[str] = Field(..., description="What the candidate did well")
    weaknesses: List[str] = Field(..., description="Gaps in the candidate's answer")
    suggested_response: str = Field(..., description="Example of a high-quality response")

class EvaluationResult(BaseModel):
    """The final evaluated outcome of the mock interview."""
    evaluation_id: str = Field(..., description="Unique identifier for the evaluation")
    interview_id: str = Field(..., description="Associated interview session ID")
    overall_score: float = Field(..., description="Average score across questions")
    evaluations: List[QuestionEvaluation] = Field(..., description="Breakdown of feedback per question")
    overall_feedback: str = Field(..., description="General feedback on candidate performance")
    next_steps: List[str] = Field(..., description="Recommended actions or weak areas to study next")
    evaluated_at: datetime = Field(default_factory=datetime.utcnow, description="Evaluation timestamp")


class WorkflowPlan(BaseModel):
    """Execution plan generated by the Planner Agent deciding which agents to run."""
    required_agents: List[str] = Field(
        ...,
        description="Ordered list of agent names to run, e.g. ['resume_analyzer', 'learning_planner']."
    )
    rationale: str = Field(..., description="Detailed strategic rationale for the selected workflow.")


class LearningPlanItem(BaseModel):
    """Structured milestone or item in a Learning Plan."""
    day_or_week: str = Field(..., description="Time frame, e.g. 'Week 1', 'Day 3'")
    topic: str = Field(..., description="Learning topic or focus module")
    description: str = Field(..., description="Detailed learning criteria and goals")
    suggested_resources: List[str] = Field(default_factory=list, description="Reference resource URLs")
    practice_exercises: List[str] = Field(default_factory=list, description="Target practice exercises")


class LearningPlan(BaseModel):
    """A personalized learning curriculum generated by the Learning Planner."""
    plan_id: str = Field(..., description="Unique identifier for this learning plan")
    items: List[LearningPlanItem] = Field(..., description="Chronological learning modules")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Timestamp when roadmap was created")


class FeedbackReport(BaseModel):
    """The final summarized report consolidating evaluation and actionable coach guidance."""
    report_id: str = Field(..., description="Unique identifier for the report")
    strengths: List[str] = Field(..., description="Candidate strengths identified across the sessions")
    weaknesses: List[str] = Field(..., description="Core candidate weaknesses identified")
    actionable_tips: List[str] = Field(..., description="Actionable step-by-step guidance for preparation")
    resources: List[str] = Field(default_factory=list, description="Curated external resource recommendation links")
    generated_at: datetime = Field(default_factory=datetime.utcnow, description="Creation timestamp of the report")

