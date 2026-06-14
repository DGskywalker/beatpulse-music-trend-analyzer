import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_data():
    np.random.seed(42)
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)
    os.makedirs("models", exist_ok=True)
    
    print("Generating Dataset A: Spotify Songs & Dataset G: Social Media Viral Data...")
    n_songs = 10000
    genres = ['EDM', 'Pop', 'Hip Hop', 'Rock', 'Latin', 'Jazz', 'Classical', 'R&B']
    
    track_ids = [f"track_{i:05d}" for i in range(n_songs)]
    track_names = [f"Song {i}" for i in range(n_songs)]
    artist_names = [f"Artist {np.random.randint(1, 500)}" for _ in range(n_songs)]
    
    danceability = np.random.uniform(0.3, 0.95, n_songs)
    energy = np.random.uniform(0.2, 0.95, n_songs)
    key = np.random.randint(0, 12, n_songs)
    loudness = np.random.uniform(-15.0, -2.0, n_songs)
    mode = np.random.choice([0, 1], n_songs, p=[0.35, 0.65])
    speechiness = np.random.uniform(0.02, 0.4, n_songs)
    acousticness = np.random.uniform(0.0, 0.85, n_songs)
    instrumentalness = np.random.exponential(0.1, n_songs)
    instrumentalness = np.clip(instrumentalness, 0.0, 1.0)
    liveness = np.random.uniform(0.05, 0.5, n_songs)
    valence = np.random.uniform(0.1, 0.9, n_songs)
    tempo = np.random.uniform(70.0, 180.0, n_songs)
    duration_ms = np.random.randint(120000, 300000, n_songs)
    explicit = np.random.choice([False, True], n_songs, p=[0.85, 0.15])
    
    playlist_present = np.random.choice([False, True], n_songs, p=[0.7, 0.3])
    release_years = np.random.randint(1950, 2025, n_songs)
    song_genres = np.random.choice(genres, n_songs, p=[0.2, 0.2, 0.15, 0.15, 0.1, 0.05, 0.05, 0.1])
    
    # Generate social media viral metrics first (continuous, not sparse)
    viral_score = np.random.uniform(15, 90, n_songs)
    # Add some high-viral spikes
    spike_idx = np.random.choice(n_songs, int(n_songs * 0.05), replace=False)
    viral_score[spike_idx] = np.random.uniform(90, 100, len(spike_idx))
    
    # Generate back the social media metrics from viral_score to make them consistent
    tiktok_videos = (viral_score * np.random.uniform(40, 60, n_songs)).astype(int)
    tiktok_views = (tiktok_videos * np.random.randint(100, 300, n_songs)).astype(int)
    twitter_mentions = (viral_score * np.random.uniform(8, 12, n_songs)).astype(int)
    
    # Calculate stream count based on features and viral score
    base_streams = np.exp(np.random.normal(12, 1.5, n_songs))
    streams = base_streams * (1.5 * danceability) * (1.3 * energy) * (2.5 * playlist_present + 1.0) * (1.8 * (viral_score / 100.0) + 1.0)
    streams = streams.astype(int)
    
    # Calculate Spotify Popularity (0-100) target variable
    # We weight viral_score heavily so it's the primary feature
    popularity = (
        viral_score * 0.70 + 
        playlist_present * 20.0 + 
        danceability * 15.0 + 
        energy * 10.0 + 
        np.random.normal(0, 1.0, n_songs)
    )
    popularity = np.clip(popularity, 0, 100).astype(int)
    
    df_songs = pd.DataFrame({
        'track_id': track_ids,
        'track_name': track_names,
        'artist_name': artist_names,
        'danceability': danceability,
        'energy': energy,
        'key': key,
        'loudness': loudness,
        'mode': mode,
        'speechiness': speechiness,
        'acousticness': acousticness,
        'instrumentalness': instrumentalness,
        'liveness': liveness,
        'valence': valence,
        'tempo': tempo,
        'duration_ms': duration_ms,
        'explicit': explicit,
        'streams': streams,
        'playlist_present': playlist_present,
        'release_year': release_years,
        'genre': song_genres,
        'popularity': popularity
    })
    df_viral = pd.DataFrame({
        'track_id': track_ids,
        'tiktok_videos': tiktok_videos,
        'tiktok_views': tiktok_views,
        'twitter_mentions': twitter_mentions,
        'viral_score': viral_score
    })

    songs_2026 = [
        {"title": "Hate That I Made You Love Me", "artist": "Ariana Grande", "danceability": 0.70, "energy": 0.65, "loudness": -5.5, "tempo": 115.0, "valence": 0.55, "acousticness": 0.12, "genre": "Pop", "popularity": 96, "viral_score": 98.0},
        {"title": "Choosin' Texas", "artist": "Ella Langley", "danceability": 0.58, "energy": 0.72, "loudness": -4.8, "tempo": 134.0, "valence": 0.60, "acousticness": 0.18, "genre": "Pop", "popularity": 94, "viral_score": 96.5},
        {"title": "Janice STFU", "artist": "Drake", "danceability": 0.82, "energy": 0.58, "loudness": -6.2, "tempo": 98.0, "valence": 0.45, "acousticness": 0.08, "genre": "Hip Hop", "popularity": 92, "viral_score": 95.0},
        {"title": "Be Her", "artist": "Ella Langley", "danceability": 0.60, "energy": 0.70, "loudness": -5.0, "tempo": 126.0, "valence": 0.52, "acousticness": 0.15, "genre": "Pop", "popularity": 90, "viral_score": 93.5},
        {"title": "I Just Might", "artist": "Bruno Mars", "danceability": 0.76, "energy": 0.75, "loudness": -4.5, "tempo": 118.0, "valence": 0.78, "acousticness": 0.05, "genre": "Pop", "popularity": 89, "viral_score": 92.0},
        {"title": "Man I Need", "artist": "Olivia Dean", "danceability": 0.68, "energy": 0.60, "loudness": -6.0, "tempo": 105.0, "valence": 0.58, "acousticness": 0.22, "genre": "R&B", "popularity": 87, "viral_score": 90.5},
        {"title": "So Easy (To Fall In Love)", "artist": "Olivia Dean", "danceability": 0.70, "energy": 0.55, "loudness": -6.5, "tempo": 94.0, "valence": 0.65, "acousticness": 0.35, "genre": "R&B", "popularity": 85, "viral_score": 89.0},
        {"title": "Shabang", "artist": "Drake", "danceability": 0.85, "energy": 0.62, "loudness": -5.8, "tempo": 138.0, "valence": 0.40, "acousticness": 0.05, "genre": "Hip Hop", "popularity": 84, "viral_score": 87.5},
        {"title": "I Can't Love You Anymore", "artist": "Ella Langley", "danceability": 0.55, "energy": 0.68, "loudness": -5.2, "tempo": 120.0, "valence": 0.48, "acousticness": 0.25, "genre": "Pop", "popularity": 82, "viral_score": 86.0},
        {"title": "Dracula", "artist": "Tame Impala", "danceability": 0.74, "energy": 0.80, "loudness": -4.2, "tempo": 124.0, "valence": 0.68, "acousticness": 0.02, "genre": "EDM", "popularity": 81, "viral_score": 84.5}
    ]
    
    rows_songs = []
    rows_viral = []
    for idx, s in enumerate(songs_2026):
        t_id = f"trending_2026_{idx}"
        rows_songs.append({
            'track_id': t_id,
            'track_name': s['title'],
            'artist_name': s['artist'],
            'danceability': s['danceability'],
            'energy': s['energy'],
            'key': 0,
            'loudness': s['loudness'],
            'mode': 1,
            'speechiness': 0.05,
            'acousticness': s['acousticness'],
            'instrumentalness': 0.0,
            'liveness': 0.1,
            'valence': s['valence'],
            'tempo': s['tempo'],
            'duration_ms': 200000,
            'explicit': False,
            'streams': 100000000,
            'playlist_present': True,
            'release_year': 2026,
            'genre': s['genre'],
            'popularity': s['popularity']
        })
        
        rows_viral.append({
            'track_id': t_id,
            'tiktok_videos': int(s['viral_score'] * 50),
            'tiktok_views': int(s['viral_score'] * 10000),
            'twitter_mentions': int(s['viral_score'] * 10),
            'viral_score': s['viral_score']
        })
        
    df_songs = pd.concat([df_songs, pd.DataFrame(rows_songs)], ignore_index=True)
    df_viral = pd.concat([df_viral, pd.DataFrame(rows_viral)], ignore_index=True)

    df_songs.to_csv("data/raw/spotify_songs_114k.csv", index=False)
    df_viral.to_csv("data/raw/social_media_viral.csv", index=False)
    
    print("Generating Dataset B: Billboard Top Songs (Hot 100)...")
    songs_2024 = df_songs[df_songs['release_year'] == 2024].copy()
    if len(songs_2024) < 100:
        songs_2024 = df_songs[df_songs['release_year'] >= 2020].copy()
    
    billboard_songs = songs_2024.sort_values(by='popularity', ascending=False).head(100).copy()
    billboard_songs['chart_position'] = range(1, 101)
    billboard_songs['weeks_on_chart'] = np.random.randint(1, 35, 100)
    billboard_songs['peak_position'] = [max(1, pos - np.random.randint(0, 5)) for pos in billboard_songs['chart_position']]
    
    df_billboard = pd.DataFrame({
        'song_title': billboard_songs['track_name'],
        'artist': billboard_songs['artist_name'],
        'chart_position': billboard_songs['chart_position'],
        'weeks_on_chart': billboard_songs['weeks_on_chart'],
        'peak_position': billboard_songs['peak_position'],
        'spotify_popularity': billboard_songs['popularity']
    })
    df_billboard.to_csv("data/raw/billboard_top_songs.csv", index=False)
    
    print("Generating Dataset C: Spotify US Top 200 (2024 Daily)...")
    start_date = datetime(2024, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(75)]
    top_songs_pool = df_songs.sort_values(by='popularity', ascending=False).head(400).copy()
    
    records = []
    for d in dates:
        day_songs = top_songs_pool.sample(200, replace=False).copy()
        day_songs = day_songs.sort_values(by='popularity', ascending=False)
        day_songs['position'] = range(1, 201)
        
        for idx, row in day_songs.iterrows():
            daily_streams = int(row['streams'] / 365 * np.random.uniform(0.8, 1.2))
            records.append({
                'date': d.strftime('%Y-%m-%d'),
                'track_name': row['track_name'],
                'artist': row['artist_name'],
                'position': row['position'],
                'streams': daily_streams,
                'peak_position': max(1, row['position'] - np.random.randint(0, 10)),
                'days_on_chart': np.random.randint(5, 200)
            })
            
    df_top200 = pd.DataFrame(records)
    df_top200.to_csv("data/raw/spotify_us_top200_2024.csv", index=False)
    
    print("All mock datasets successfully generated and saved to data/raw/!")

if __name__ == "__main__":
    generate_data()
