import os
import json
import yaml
import joblib
import numpy as np
import pandas as pd
import urllib.request
import urllib.parse
import ssl
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import List, Optional

from src.feature_engineering import FeatureEngineer
from src.trend_integration import TrendIntegrator

app = FastAPI(title="Combined Entertainment Trend Analyzer API")

# Define paths and configs
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

models_dir = config["paths"]["models"]

# Global placeholders for models and transformers
engineer = FeatureEngineer()
trend_integrator = TrendIntegrator()
song_pop_model = None
song_hit_model = None
song_features = []

try:
    # Load transformers and models
    engineer.load_transformers(models_dir)
    song_pop_model = joblib.load(os.path.join(models_dir, "song_popularity_rf.pkl"))
    song_hit_model = joblib.load(os.path.join(models_dir, "song_hit_rf.pkl"))
    
    # Load features list
    with open(os.path.join(models_dir, "song_features.json"), "r") as f:
        song_features = json.load(f)
        
    print("Model assets loaded successfully.")
except Exception as e:
    print(f"Error loading models or transformers: {e}")
    print("Please ensure models are trained first.")

# --- Pydantic Schemas for Predictions ---
class SongPredictRequest(BaseModel):
    track_name: str = Field(default="New Release")
    artist_name: str = Field(default="Popular Artist")
    genre: str = Field(default="Pop")
    danceability: float = Field(default=0.55, ge=0.0, le=1.0)
    energy: float = Field(default=0.50, ge=0.0, le=1.0)
    loudness: float = Field(default=-9.0, ge=-60.0, le=0.0)
    tempo: float = Field(default=100.0, ge=0.0, le=500.0)
    duration_ms: int = Field(default=180000, ge=1000)
    valence: float = Field(default=0.40, ge=0.0, le=1.0)
    acousticness: float = Field(default=0.30, ge=0.0, le=1.0)
    playlist_present: bool = Field(default=False)
    release_year: int = Field(default=2026, ge=1921, le=2026)

# --- Routes ---

@app.post("/api/predict/song")
def predict_song(req: SongPredictRequest):
    if song_pop_model is None or song_hit_model is None:
        raise HTTPException(status_code=500, detail="Song models are not loaded.")
        
    try:
        # 1. Calculate composite trend score using name/artist
        trend_score = trend_integrator.calculate_composite_trend_score(
            "custom_track_id", req.track_name, req.artist_name
        )
        
        # 2. Build input dataframe
        song_dict = {
            "track_id": ["custom_track_id"],
            "track_name": [req.track_name],
            "artist_name": [req.artist_name],
            "danceability": [req.danceability],
            "energy": [req.energy],
            "loudness": [req.loudness],
            "tempo": [req.tempo],
            "duration_ms": [req.duration_ms],
            "valence": [req.valence],
            "acousticness": [req.acousticness],
            "playlist_present": [req.playlist_present],
            "release_year": [req.release_year],
            "genre": [req.genre],
            "popularity": [0] # dummy
        }
        df_input = pd.DataFrame(song_dict)
        
        # 3. Add trend features
        social_df = pd.DataFrame({
            "track_id": ["custom_track_id"],
            "viral_score": [trend_score],
            "tiktok_videos": [1000],
            "tiktok_views": [10000],
            "twitter_mentions": [500]
        })
        df_trends = engineer.add_trend_features(df_input, social_df)
        
        # 4. Feature engineer
        df_processed = engineer.engineer_song_features(df_trends, is_training=False)
        
        # Ensure all columns exist (one-hot columns for genre might be missing if genre is new)
        for col in song_features:
            if col not in df_processed.columns:
                df_processed[col] = 0.0
                
        X = df_processed[song_features]
        
        # 5. Predict
        popularity_pred = float(song_pop_model.predict(X)[0])
        hit_pred_class = int(song_hit_model.predict(X)[0])
        hit_prob = float(song_hit_model.predict_proba(X)[0][1])
        
        # Calculate factor comparisons against 2026 trending song characteristics
        factors = [
            {
                "name": "Danceability Score",
                "value": f"{req.danceability:.2f}",
                "target": ">= 0.65",
                "status": "PASS" if req.danceability >= 0.65 else "FAIL",
                "message": f"Danceability is {req.danceability:.2f} (Trending average: 0.70)"
            },
            {
                "name": "Energy Level",
                "value": f"{req.energy:.2f}",
                "target": ">= 0.60",
                "status": "PASS" if req.energy >= 0.60 else "FAIL",
                "message": f"Energy level is {req.energy:.2f} (Trending average: 0.67)"
            },
            {
                "name": "Genre Alignment",
                "value": req.genre,
                "target": "Pop/Hip Hop/R&B/EDM",
                "status": "PASS" if req.genre in ["Pop", "Hip Hop", "R&B", "EDM"] else "FAIL",
                "message": f"Genre is {req.genre} (Trending: Pop/Hip Hop/R&B/EDM)"
            },
            {
                "name": "Viral Traction Trend",
                "value": f"{trend_score:.1f}%",
                "target": ">= 80.0%",
                "status": "PASS" if trend_score >= 80.0 else "FAIL",
                "message": f"Viral score is {trend_score:.1f}% (Trending average: 90%)"
            },
            {
                "name": "Playlist Insertion",
                "value": "Yes" if req.playlist_present else "No",
                "target": "Yes",
                "status": "PASS" if req.playlist_present else "FAIL",
                "message": "Featured in active playlists" if req.playlist_present else "Needs editorial playlist push"
            }
        ]
        
        passes = sum(1 for f in factors if f["status"] == "PASS")
        if passes >= 4:
            verdict = "High Potential: Strong match with dominant trending hit markers. Social and audio metrics indicate high success probability."
        elif passes >= 2:
            verdict = "Moderate Potential: Partially matches current trending characteristics. Success depends on boosting viral traction or tuning audio features."
        else:
            verdict = "Low Potential: Does not align with today's trending hits. Needs increased danceability/energy and better playlist/viral support."

        return {
            "track_name": req.track_name,
            "artist_name": req.artist_name,
            "predicted_popularity": round(popularity_pred, 1),
            "is_hit": bool(hit_pred_class),
            "hit_probability": round(hit_prob, 3),
            "trend_score": round(trend_score, 1),
            "factors": factors,
            "verdict": verdict
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")



@app.get("/api/predictions/trending-songs")
def get_trending_songs():
    # Pre-calculated list of famous songs/candidates for display on dashboard
    candidates = [
        {"title": "Hate That I Made You Love Me", "artist": "Ariana Grande", "danceability": 0.70, "energy": 0.65, "loudness": -5.5, "tempo": 115.0, "valence": 0.55, "acousticness": 0.12, "genre": "Pop", "playlist_present": True},
        {"title": "Choosin' Texas", "artist": "Ella Langley", "danceability": 0.58, "energy": 0.72, "loudness": -4.8, "tempo": 134.0, "valence": 0.60, "acousticness": 0.18, "genre": "Pop", "playlist_present": True},
        {"title": "Janice STFU", "artist": "Drake", "danceability": 0.82, "energy": 0.58, "loudness": -6.2, "tempo": 98.0, "valence": 0.45, "acousticness": 0.08, "genre": "Hip Hop", "playlist_present": True},
        {"title": "Be Her", "artist": "Ella Langley", "danceability": 0.60, "energy": 0.70, "loudness": -5.0, "tempo": 126.0, "valence": 0.52, "acousticness": 0.15, "genre": "Pop", "playlist_present": True},
        {"title": "I Just Might", "artist": "Bruno Mars", "danceability": 0.76, "energy": 0.75, "loudness": -4.5, "tempo": 118.0, "valence": 0.78, "acousticness": 0.05, "genre": "Pop", "playlist_present": True},
        {"title": "Man I Need", "artist": "Olivia Dean", "danceability": 0.68, "energy": 0.60, "loudness": -6.0, "tempo": 105.0, "valence": 0.58, "acousticness": 0.22, "genre": "R&B", "playlist_present": True},
        {"title": "So Easy (To Fall In Love)", "artist": "Olivia Dean", "danceability": 0.70, "energy": 0.55, "loudness": -6.5, "tempo": 94.0, "valence": 0.65, "acousticness": 0.35, "genre": "R&B", "playlist_present": True},
        {"title": "Shabang", "artist": "Drake", "danceability": 0.85, "energy": 0.62, "loudness": -5.8, "tempo": 138.0, "valence": 0.40, "acousticness": 0.05, "genre": "Hip Hop", "playlist_present": True},
        {"title": "I Can't Love You Anymore", "artist": "Ella Langley", "danceability": 0.55, "energy": 0.68, "loudness": -5.2, "tempo": 120.0, "valence": 0.48, "acousticness": 0.25, "genre": "Pop", "playlist_present": True},
        {"title": "Dracula", "artist": "Tame Impala", "danceability": 0.74, "energy": 0.80, "loudness": -4.2, "tempo": 124.0, "valence": 0.68, "acousticness": 0.02, "genre": "EDM", "playlist_present": True}
    ]
    
    results = []
    for song in candidates:
        trend_score = trend_integrator.calculate_composite_trend_score("trending_" + song["title"], song["title"], song["artist"])
        
        song_dict = {
            "track_id": ["trending_" + song["title"]],
            "track_name": [song["title"]],
            "artist_name": [song["artist"]],
            "danceability": [song["danceability"]],
            "energy": [song["energy"]],
            "loudness": [song["loudness"]],
            "tempo": [song["tempo"]],
            "duration_ms": [200000],
            "valence": [song["valence"]],
            "acousticness": [song["acousticness"]],
            "playlist_present": [song["playlist_present"]],
            "release_year": [2026],
            "genre": [song["genre"]],
            "popularity": [0]
        }
        df_input = pd.DataFrame(song_dict)
        
        social_df = pd.DataFrame({
            "track_id": ["trending_" + song["title"]],
            "viral_score": [trend_score],
            "tiktok_videos": [50000],
            "tiktok_views": [1200000],
            "twitter_mentions": [8000]
        })
        df_trends = engineer.add_trend_features(df_input, social_df)
        df_processed = engineer.engineer_song_features(df_trends, is_training=False)
        
        for col in song_features:
            if col not in df_processed.columns:
                df_processed[col] = 0.0
                
        X = df_processed[song_features]
        hit_prob = float(song_hit_model.predict_proba(X)[0][1])
        pop_pred = float(song_pop_model.predict(X)[0])
        
        results.append({
            "title": song["title"],
            "artist": song["artist"],
            "popularity": round(pop_pred, 1),
            "hit_probability": round(hit_prob * 100, 1),
            "trend_score": round(trend_score, 1),
            "is_hit": hit_prob >= 0.5
        })
        
    return results



@app.get("/api/charts/spotify-top200")
def get_spotify_top200():
    # Sample Top 5 US Spotify daily charts corresponding to mockup
    return [
        {"rank": 1, "title": "Hate That I Made You Love Me", "artist": "Ariana Grande", "streams": 4820000, "trend": "+127%", "is_up": True},
        {"rank": 2, "title": "Choosin' Texas", "artist": "Ella Langley", "streams": 3950000, "trend": "+89%", "is_up": True},
        {"rank": 3, "title": "Janice STFU", "artist": "Drake", "streams": 3120000, "trend": "+67%", "is_up": True},
        {"rank": 4, "title": "Be Her", "artist": "Ella Langley", "streams": 2840000, "trend": "+45%", "is_up": True},
        {"rank": 5, "title": "I Just Might", "artist": "Bruno Mars", "streams": 2650000, "trend": "+32%", "is_up": True}
    ]

@app.get("/api/genres/stats")
def get_genre_stats():
    # Hit rates statistics per music genre matching mock requirements
    return {
        "music": [
            {"genre": "EDM", "hit_rate": 94, "trend": "+12%", "is_up": True},
            {"genre": "POP", "hit_rate": 91, "trend": "+8%", "is_up": True},
            {"genre": "HIP HOP", "hit_rate": 87, "trend": "-3%", "is_up": False},
            {"genre": "LATIN", "hit_rate": 83, "trend": "+15%", "is_up": True},
            {"genre": "ROCK", "hit_rate": 72, "trend": "-5%", "is_up": False}
        ]
    }

# --- Search Internet Verification Endpoint ---

@app.get("/api/search")
def search_internet(q: str):
    if not q:
        return []
    
    encoded_q = urllib.parse.quote(q)
    
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        url = f"https://itunes.apple.com/search?term={encoded_q}&entity=song&country=us&limit=15"
            
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx) as response:
            data = json.loads(response.read().decode('utf-8'))
            raw_results = data.get('results', [])
    except Exception as e:
        print(f"Internet search error: {e}")
        return []
        
    formatted = []
    for r in raw_results:
        if r.get('kind') == 'song':
            release_date = r.get('releaseDate')
            year = 2026
            if release_date and isinstance(release_date, str) and len(release_date) >= 4:
                try:
                    year = int(release_date[:4])
                except ValueError:
                    pass
            formatted.append({
                "title": r.get('trackName', 'Unknown Title'),
                "artist": r.get('artistName', 'Unknown Artist'),
                "genre": r.get('primaryGenreName', 'Pop'),
                "year": year,
                "duration_ms": r.get('trackTimeMillis', 180000) or 180000,
                "artwork_url": r.get('artworkUrl100', '')
            })
                
    return formatted[:10]

# --- Serve Static UI Files ---

@app.get("/")
def serve_index():
    return FileResponse("src/static/index.html")

# Mount static folder
app.mount("/", StaticFiles(directory="src/static"), name="static")
