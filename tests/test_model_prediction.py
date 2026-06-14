import pytest
import os
import json
import joblib
import pandas as pd
from fastapi.testclient import TestClient
from src.prediction_api import app

client = TestClient(app)

def test_api_startup():
    # Verify that the models and features can be loaded
    models_dir = "models"
    assert os.path.exists(os.path.join(models_dir, "song_popularity_rf.pkl"))
    assert os.path.exists(os.path.join(models_dir, "song_hit_rf.pkl"))
    assert os.path.exists(os.path.join(models_dir, "song_features.json"))

def test_get_endpoints():
    # Test GET endpoints for frontend dashboard
    response = client.get("/api/predictions/trending-songs")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert "title" in data[0]
    assert "artist" in data[0]
    assert "popularity" in data[0]
    assert "hit_probability" in data[0]
    assert "is_hit" in data[0]



    response = client.get("/api/charts/spotify-top200")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 5
    assert data[0]["rank"] == 1

    response = client.get("/api/genres/stats")
    assert response.status_code == 200
    data = response.json()
    assert "music" in data

def test_predict_song_post():
    # Test POST route for song prediction
    payload = {
        "track_name": "Test Song",
        "artist_name": "Test Artist",
        "genre": "Pop",
        "danceability": 0.8,
        "energy": 0.7,
        "loudness": -5.0,
        "tempo": 120.0,
        "duration_ms": 180000,
        "valence": 0.6,
        "acousticness": 0.2,
        "playlist_present": True
    }
    response = client.post("/api/predict/song", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["track_name"] == "Test Song"
    assert "predicted_popularity" in data
    assert "hit_probability" in data
    assert "is_hit" in data
    assert 0 <= data["predicted_popularity"] <= 100
    assert 0 <= data["hit_probability"] <= 1.0


