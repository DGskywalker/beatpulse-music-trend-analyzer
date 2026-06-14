import pandas as pd
import numpy as np
from pathlib import Path
import yaml

class DataLoader:
    def __init__(self, config_path="config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
    
    def load_spotify_songs(self) -> pd.DataFrame:
        path = self.config["datasets"]["spotify_songs"]
        if not Path(path).exists():
            raise FileNotFoundError(f"Spotify songs dataset not found at {path}. Run data generator first.")
        df = pd.read_csv(path)
        required_cols = ["track_id", "track_name", "artist_name", "danceability", "energy", "loudness", 
                         "tempo", "duration_ms", "genre", "popularity", "playlist_present"]
        assert all(col in df.columns for col in required_cols), f"Missing columns in spotify songs: {set(required_cols) - set(df.columns)}"
        df = df.dropna(subset=["popularity", "track_id"])
        df["popularity"] = df["popularity"].clip(0, 100)
        return df
    
    def load_billboard_songs(self) -> pd.DataFrame:
        path = self.config["datasets"]["billboard_songs"]
        if not Path(path).exists():
            raise FileNotFoundError(f"Billboard songs dataset not found at {path}. Run data generator first.")
        df = pd.read_csv(path)
        required_cols = ["song_title", "artist", "chart_position", "weeks_on_chart", "peak_position", "spotify_popularity"]
        assert all(col in df.columns for col in required_cols), f"Missing columns in Billboard songs: {set(required_cols) - set(df.columns)}"
        df["is_hit"] = df["chart_position"] <= 10
        return df
    
    def load_spotify_top200_2024(self) -> pd.DataFrame:
        path = self.config["datasets"]["spotify_top200"]
        if not Path(path).exists():
            raise FileNotFoundError(f"Spotify US Top 200 dataset not found at {path}. Run data generator first.")
        df = pd.read_csv(path)
        required_cols = ["date", "track_name", "artist", "position", "streams", "peak_position", "days_on_chart"]
        assert all(col in df.columns for col in required_cols), f"Missing columns in US Top 200: {set(required_cols) - set(df.columns)}"
        df["date"] = pd.to_datetime(df["date"])
        # Calculate daily trend score normalized by max streams
        max_streams = df["streams"].max()
        df["trend_score"] = df["streams"] / (max_streams if max_streams > 0 else 1)
        return df
    
    def load_social_media(self) -> pd.DataFrame:
        path = self.config["datasets"]["social_media"]
        if not Path(path).exists():
            raise FileNotFoundError(f"Social media dataset not found at {path}. Run data generator first.")
        df = pd.read_csv(path)
        required_cols = ["track_id", "tiktok_videos", "tiktok_views", "twitter_mentions", "viral_score"]
        assert all(col in df.columns for col in required_cols), f"Missing columns in social media: {set(required_cols) - set(df.columns)}"
        return df

    def load_all_datasets(self) -> dict:
        return {
            "spotify_songs": self.load_spotify_songs(),
            "billboard_songs": self.load_billboard_songs(),
            "spotify_top200": self.load_spotify_top200_2024(),
            "social_media": self.load_social_media()
        }

if __name__ == "__main__":
    loader = DataLoader()
    try:
        data = loader.load_all_datasets()
        for k, v in data.items():
            print(f"Loaded {k}: shape={v.shape}")
    except Exception as e:
        print(f"Data loading failed: {e}")
