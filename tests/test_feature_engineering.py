import pytest
import pandas as pd
import numpy as np
import os
from src.feature_engineering import FeatureEngineer

def test_song_feature_engineering():
    engineer = FeatureEngineer()
    
    # Mock song data
    songs_data = pd.DataFrame({
        'track_id': ['test_1', 'test_2'],
        'track_name': ['Song A', 'Song B'],
        'artist_name': ['Artist A', 'Artist B'],
        'danceability': [0.8, 0.4],
        'energy': [0.9, 0.3],
        'key': [1, 2],
        'loudness': [-5.0, -12.0],
        'mode': [1, 0],
        'speechiness': [0.05, 0.08],
        'acousticness': [0.1, 0.8],
        'instrumentalness': [0.0, 0.5],
        'liveness': [0.2, 0.1],
        'valence': [0.7, 0.2],
        'tempo': [120.0, 95.0],
        'duration_ms': [180000, 240000],
        'explicit': [False, True],
        'streams': [1000000, 20000],
        'playlist_present': [True, False],
        'release_year': [2022, 2010],
        'genre': ['Pop', 'Rock'],
        'popularity': [80, 40]
    })
    
    # Mock social media data
    social_data = pd.DataFrame({
        'track_id': ['test_1', 'test_2'],
        'tiktok_videos': [5000, 100],
        'tiktok_views': [150000, 2000],
        'twitter_mentions': [800, 10],
        'viral_score': [75.0, 10.0]
    })
    
    # Merge and process
    merged = engineer.add_trend_features(songs_data, social_data)
    assert 'trend_score' in merged.columns
    assert 'trend_score_scaled' in merged.columns
    
    processed = engineer.engineer_song_features(merged, is_training=True)
    
    # Check interaction columns
    assert 'danceability_energy' in processed.columns
    assert 'loudness_tempo' in processed.columns
    assert 'duration_valence' in processed.columns
    assert 'genre_Pop' in processed.columns
    assert 'genre_Rock' in processed.columns
    assert 'is_recent' in processed.columns
    assert 'is_hit' in processed.columns
    
    # Verify values are scaled between 0 and 1
    assert 0.0 <= processed['danceability'].min() <= 1.0
    assert 0.0 <= processed['danceability'].max() <= 1.0


