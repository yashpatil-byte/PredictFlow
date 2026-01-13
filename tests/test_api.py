"""
Tests for PredictFlow API.
"""

import pytest
from fastapi.testclient import TestClient
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from src.api.rest import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict_endpoint():
    """Test prediction endpoint."""
    response = client.post(
        "/predict",
        json={
            "user_id": "123",
            "features": {
                "age": 25,
                "purchase_history": 5,
                "session_duration": 1200
            }
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "confidence" in data
    assert "latency_ms" in data


def test_batch_predict():
    """Test batch prediction endpoint."""
    response = client.post(
        "/predict/batch",
        json={
            "requests": [
                {
                    "user_id": "123",
                    "features": {"age": 25, "purchase_history": 5}
                },
                {
                    "user_id": "456",
                    "features": {"age": 30, "purchase_history": 10}
                }
            ]
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "predictions" in data
    assert len(data["predictions"]) == 2

