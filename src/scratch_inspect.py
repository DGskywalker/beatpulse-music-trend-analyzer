import pandas as pd
from src.data_loader import DataLoader
from src.feature_engineering import FeatureEngineer

loader = DataLoader()
songs = loader.load_spotify_songs()
social = loader.load_social_media()

print("Songs track_id sample:", list(songs['track_id'].head(5)))
print("Social track_id sample:", list(social['track_id'].head(5)))

engineer = FeatureEngineer()
merged = pd.merge(songs, social, on="track_id", how="left")
print("Null count in viral_score after merge:", merged['viral_score'].isna().sum())

print("\nFirst 5 rows of merged:")
print(merged[['track_id', 'popularity', 'viral_score', 'playlist_present']].head(5))

print("\nCorrelations:")
print(merged[['popularity', 'viral_score', 'playlist_present', 'danceability', 'energy']].corr()['popularity'])
