import os
import yaml
import joblib
import pandas as pd
import numpy as np
from sklearn.metrics import (
    mean_absolute_error, mean_squared_error, r2_score,
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report
)

from src.data_loader import DataLoader
from src.feature_engineering import FeatureEngineer

class ModelEvaluator:
    def __init__(self, config_path="config.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        self.loader = DataLoader(config_path)
        self.engineer = FeatureEngineer()
        
    def evaluate_all(self):
        models_dir = self.config["paths"]["models"]
        
        # Load models
        print("Loading models and transformers for evaluation...")
        self.engineer.load_transformers(models_dir)
        reg_model = joblib.load(os.path.join(models_dir, "song_popularity_rf.pkl"))
        clf_model = joblib.load(os.path.join(models_dir, "song_hit_rf.pkl"))
        
        # Load feature column names
        import json
        with open(os.path.join(models_dir, "song_features.json"), "r") as f:
            song_features = json.load(f)
            
        print("Evaluating Song Models...")
        songs = self.loader.load_spotify_songs()
        social = self.loader.load_social_media()
        
        # Feature processing
        songs_with_trends = self.engineer.add_trend_features(songs, social)
        processed_songs = self.engineer.engineer_song_features(songs_with_trends, is_training=False)
        
        X_song = processed_songs[song_features].fillna(0)
        
        # Evaluate Song Popularity
        y_reg = processed_songs["popularity"]
        preds_reg = reg_model.predict(X_song)
        mae = mean_absolute_error(y_reg, preds_reg)
        rmse = np.sqrt(mean_squared_error(y_reg, preds_reg))
        r2 = r2_score(y_reg, preds_reg)
        
        print("\n=== SONG POPULARITY REGRESSION ===")
        print(f"Mean Absolute Error (MAE): {mae:.4f} (Target <= 8.5)")
        print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
        print(f"R-squared (R2): {r2:.4f}")
        
        # Evaluate Song Hit
        y_clf = processed_songs["is_hit"]
        preds_clf = clf_model.predict(X_song)
        proba_clf = clf_model.predict_proba(X_song)[:, 1]
        
        acc_song = accuracy_score(y_clf, preds_clf)
        auc_song = roc_auc_score(y_clf, proba_clf)
        
        print("\n=== SONG HIT CLASSIFICATION ===")
        print(f"Accuracy: {acc_song*100:.2f}% (Target >= 84%)")
        print(f"ROC AUC: {auc_song:.4f}")
        print("\nClassification Report:")
        print(classification_report(y_clf, preds_clf))
        print("Confusion Matrix:")
        print(confusion_matrix(y_clf, preds_clf))
        
        return {
            "song_popularity_mae": mae,
            "song_hit_accuracy": acc_song
        }

if __name__ == "__main__":
    evaluator = ModelEvaluator()
    evaluator.evaluate_all()
