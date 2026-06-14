import os
import yaml
import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, accuracy_score, roc_auc_score

from src.data_loader import DataLoader
from src.feature_engineering import FeatureEngineer

class ModelTrainer:
    def __init__(self, config_path="config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        self.loader = DataLoader(config_path)
        self.engineer = FeatureEngineer()
        
    def train_song_models(self):
        print("Training Song Models...")
        # Load datasets
        songs = self.loader.load_spotify_songs()
        social = self.loader.load_social_media()
        
        # Merge trends
        songs_with_trends = self.engineer.add_trend_features(songs, social)
        
        # Process features
        processed_songs = self.engineer.engineer_song_features(songs_with_trends, is_training=True)
        
        # Define feature columns
        base_features = [
            "danceability", "energy", "loudness", "tempo", 
            "duration_ms", "valence", "acousticness",
            "danceability_energy", "loudness_tempo", "duration_valence",
            "release_decade", "is_recent",
            "trend_score_scaled", "chart_duration", "playlist_trend",
            "trend_danceability", "trend_energy"
        ]
        # Include one-hot encoded genre columns
        genre_cols = [col for col in processed_songs.columns if col.startswith("genre_")]
        feature_cols = base_features + genre_cols
        
        X = processed_songs[feature_cols].fillna(0)
        
        # --- 1. Popularity Regression ---
        y_reg = processed_songs["popularity"]
        X_train, X_test, y_train, y_test = train_test_split(X, y_reg, test_size=0.2, random_state=42)
        
        cfg_reg = self.config["models"]["song_popularity"]
        reg_model = RandomForestRegressor(
            n_estimators=cfg_reg["n_estimators"],
            max_depth=cfg_reg["max_depth"],
            random_state=cfg_reg["random_state"]
        )
        print("Fitting Random Forest Regressor for Song Popularity...")
        reg_model.fit(X_train, y_train)
        
        preds_reg = reg_model.predict(X_test)
        mae = mean_absolute_error(y_test, preds_reg)
        print(f"Song Popularity Model - MAE: {mae:.2f} (Target: <=8.5 points)")
        
        # Print Feature Importance to check Trend Score contribution
        importances = reg_model.feature_importances_
        feat_imp_df = pd.DataFrame({'feature': feature_cols, 'importance': importances})
        feat_imp_df = feat_imp_df.sort_values(by='importance', ascending=False)
        print("\nSong Popularity Feature Importance:")
        print(feat_imp_df.head(6))
        
        # Calculate trend importance contribution (sum of all trend-related features)
        trend_feat_names = ["trend_score_scaled", "playlist_trend", "trend_danceability", "trend_energy"]
        trend_importance = feat_imp_df[feat_imp_df['feature'].isin(trend_feat_names)]['importance'].sum()
        print(f"Total Trend Feature Contribution: {trend_importance * 100:.2f}% (Target: >=15%)\n")
        
        # --- 2. Song Hit Classification ---
        y_clf = processed_songs["is_hit"]
        X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X, y_clf, test_size=0.2, random_state=42)
        
        cfg_clf = self.config["models"]["song_hit"]
        clf_model = RandomForestClassifier(
            n_estimators=cfg_clf["n_estimators"],
            max_depth=cfg_clf["max_depth"],
            random_state=cfg_clf["random_state"]
        )
        print("Fitting Random Forest Classifier for Song Hit Status...")
        clf_model.fit(X_train_c, y_train_c)
        
        preds_clf = clf_model.predict(X_test_c)
        acc = accuracy_score(y_test_c, preds_clf)
        auc = roc_auc_score(y_test_c, clf_model.predict_proba(X_test_c)[:, 1])
        print(f"Song Hit Classifier - Accuracy: {acc*100:.2f}% (Target: >=84%), AUC: {auc:.2f}\n")
        
        # Save models and transformers
        models_dir = self.config["paths"]["models"]
        os.makedirs(models_dir, exist_ok=True)
        
        joblib.dump(reg_model, os.path.join(models_dir, "song_popularity_rf.pkl"))
        joblib.dump(clf_model, os.path.join(models_dir, "song_hit_rf.pkl"))
        
        # Save feature column names for server consistency
        with open(os.path.join(models_dir, "song_features.json"), "w") as f:
            import json
            json.dump(feature_cols, f)
            
        print("Song models trained and saved.")
        return mae, acc
        
    def train_all(self):
        mae, song_acc = self.train_song_models()
        
        # Save all fitted transformers
        self.engineer.save_transformers(self.config["paths"]["models"])

        # Write validation weights/config summary
        trend_weights = {
            "spotify_weight": self.config["trends"]["spotify_weight"],
            "tiktok_weight": self.config["trends"]["tiktok_weight"],
            "twitter_weight": self.config["trends"]["twitter_weight"]
        }
        with open(os.path.join(self.config["paths"]["models"], "trend_weights.json"), "w") as f:
            import json
            json.dump(trend_weights, f)
            
        print("=== Final Model Training Results ===")
        print(f"Song Popularity MAE: {mae:.4f} (Target <= 8.5)")
        print(f"Song Hit Accuracy: {song_acc*100:.2f}% (Target >= 84%)")

if __name__ == "__main__":
    trainer = ModelTrainer()
    trainer.train_all()
