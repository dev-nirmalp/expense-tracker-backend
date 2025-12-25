import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


import pandas as pd
import joblib
from sentence_transformers import SentenceTransformer
from sklearn.neighbors import KNeighborsClassifier

from utils.text_cleaner import clean_text


def train_and_save_model():
    """
    Trains a BERT + KNN text classification model
    and saves it to disk.
    """

    # ------------------------------------------------------------------
    # 1. Load training data
    # ------------------------------------------------------------------
    train_df = pd.read_csv("model/training_data.csv")

    # Ensure required columns exist
    required_columns = {"description", "category"}
    if not required_columns.issubset(train_df.columns):
        raise ValueError("CSV must contain 'description' and 'category' columns")

    # Drop rows with missing values
    train_df.dropna(subset=["description", "category"], inplace=True)

    # ------------------------------------------------------------------
    # 2. Clean text data
    # ------------------------------------------------------------------
    train_df["cleaned"] = train_df["description"].apply(clean_text)

    # ------------------------------------------------------------------
    # 3. Generate BERT sentence embeddings
    # ------------------------------------------------------------------
    embedder = SentenceTransformer("all-MiniLM-L6-v2")

    X = embedder.encode(
        train_df["cleaned"].tolist(),
        show_progress_bar=True
    )

    y = train_df["category"].tolist()

    # ------------------------------------------------------------------
    # 4. Train KNN classifier
    # ------------------------------------------------------------------
    knn = KNeighborsClassifier(
        n_neighbors=3,
        weights="distance"
    )

    knn.fit(X, y)

    # ------------------------------------------------------------------
    # 5. Save trained model
    # ------------------------------------------------------------------
    model_artifact = {
        "knn": knn,
        "embedder_name": "all-MiniLM-L6-v2"
    }

    joblib.dump(model_artifact, "model/knn_bert_model.pkl")

    print("✅ BERT + KNN model trained and saved successfully.")


if __name__ == "__main__":
    train_and_save_model()
