import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    """Verifies the health check endpoint returns 200 and is healthy."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_generate_roadmap_endpoint():
    """Verifies that the learning plan generation endpoint returns the correct structure."""
    payload = {
        "user_profile": {
            "target_company": "Google",
            "target_role": "Senior Software Engineer",
            "experience_level": "Senior",
            "days_available": 30,
            "weak_topics": ["System Design", "Concurrency"],
            "resume_text": "Experienced software engineer specializing in backend systems."
        }
    }
    response = client.post("/api/v1/generate-roadmap", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "plan_id" in data
    assert "items" in data
    assert len(data["items"]) > 0
    # Check that item keys match LearningPlanItem
    first_item = data["items"][0]
    assert "day_or_week" in first_item
    assert "topic" in first_item
    assert "description" in first_item

def test_evaluate_endpoint():
    """Verifies that the evaluation endpoint handles mock transcripts and returns a FeedbackReport."""
    payload = {
        "interview_id": "test_session_123",
        "turns": [
            {
                "question_id": "q1",
                "question_text": "How do you handle scaling a database?",
                "user_answer": "I would use read replicas, caching, and sharding."
            }
        ],
        "duration_minutes": 5.5
    }
    response = client.post("/api/v1/evaluate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "report_id" in data
    assert "strengths" in data
    assert "weaknesses" in data
    assert "actionable_tips" in data
