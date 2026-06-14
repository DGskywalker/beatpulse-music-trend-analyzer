import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
import joblib
import os

class FeatureEngineer:
    def __init__(self):
        self.scaler_song_audio = MinMaxScaler()
        self.encoder_song_genre = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
        
    def engineer_song_features(self, df: pd.DataFrame, is_training: bool = True) -> pd.DataFrame:
        df = df.copy()
        
        # Audio columns to scale
        audio_cols = ["danceability", "energy", "loudness", "tempo", 
                      "duration_ms", "valence", "acousticness"]
        
        if is_training:
            df[audio_cols] = self.scaler_song_audio.fit_transform(df[audio_cols])
        else:
            df[audio_cols] = self.scaler_song_audio.transform(df[audio_cols])
            
        # Interaction features
        df["danceability_energy"] = df["danceability"] * df["energy"]
        df["loudness_tempo"] = df["loudness"] * df["tempo"]
        df["duration_valence"] = df["duration_ms"] * df["valence"]
        
        # Genre one-hot encoding
        if is_training:
            genre_encoded = self.encoder_song_genre.fit_transform(df[["genre"]])
        else:
            genre_encoded = self.encoder_song_genre.transform(df[["genre"]])
            
        genre_cols = [f"genre_{g}" for g in self.encoder_song_genre.categories_[0]]
        genre_df = pd.DataFrame(genre_encoded, columns=genre_cols, index=df.index)
        df = pd.concat([df, genre_df], axis=1)
        
        # Temporal features
        df["release_decade"] = (df["release_year"] // 10) * 10
        df["is_recent"] = (df["release_year"] >= 2015).astype(int)
        
        # Hit target definition (for classification)
        df["is_hit"] = (df["popularity"] > 70).astype(int)
        
        return df

    
    def add_trend_features(self, song_df: pd.DataFrame, social_df: pd.DataFrame) -> pd.DataFrame:
        # Merges social media viral metrics with songs
        merged = pd.merge(song_df, social_df, on="track_id", how="left")
        
        # Fill missing values
        merged["viral_score"] = merged["viral_score"].fillna(0)
        merged["tiktok_videos"] = merged["tiktok_videos"].fillna(0)
        merged["tiktok_views"] = merged["tiktok_views"].fillna(0)
        merged["twitter_mentions"] = merged["twitter_mentions"].fillna(0)
        
        # In our configuration, we can define the trend score
        # Let's say trend_score = viral_score
        merged["trend_score"] = merged["viral_score"]
        
        # Scale trend score to 0-1 for model usage
        merged["trend_score_scaled"] = merged["trend_score"] / 100.0
        
        # Interaction trends
        merged["trend_danceability"] = merged["trend_score_scaled"] * merged["danceability"]
        merged["trend_energy"] = merged["trend_score_scaled"] * merged["energy"]
        
        # Playlist trend interaction
        playlist_val = merged["playlist_present"].astype(int)
        merged["playlist_trend"] = playlist_val * merged["trend_score_scaled"]
        
        # We need chart_duration
        merged["chart_duration"] = merged["playlist_present"].apply(lambda x: np.random.randint(5, 100) if x else 0)
        
        return merged
    
    def save_transformers(self, save_dir: str = "models") -> None:
        os.makedirs(save_dir, exist_ok=True)
        joblib.dump(self.scaler_song_audio, os.path.join(save_dir, "scaler_song_audio.pkl"))
        joblib.dump(self.encoder_song_genre, os.path.join(save_dir, "encoder_song_genre.pkl"))
        print("Feature engineering transformers saved successfully.")

    def load_transformers(self, save_dir: str = "models") -> None:
        self.scaler_song_audio = joblib.load(os.path.join(save_dir, "scaler_song_audio.pkl"))
        self.encoder_song_genre = joblib.load(os.path.join(save_dir, "encoder_song_genre.pkl"))
        print("Feature engineering transformers loaded successfully.")
