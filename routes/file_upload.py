#for dataframe manipulation
import numpy as np 
import pandas as pd

#regular expression toolkit
import re

#NLP toolkits
import nltk
from nltk.tokenize import word_tokenize

#for downloading BERT
from sentence_transformers import SentenceTransformer

#for finding most similar text vectors
from sklearn.metrics.pairwise import cosine_similarity

from fastapi import APIRouter, UploadFile, File
from fastapi.responses import ORJSONResponse
import io
from utils.text_cleaner import clean_text, clean_text_BERT


async def upload_csv():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(BASE_DIR, "testdata.csv")
    print("CSV Path:", csv_path)
    try:
        print("Loading trained model...")
        model_data = joblib.load("model/knn_bert_model.pkl")

        knn = model_data["knn"]
        embedder_name = model_data["embedder_name"]

        embedder = SentenceTransformer(embedder_name)
        print("🤖 Loading embedder:", embedder_name)
        df = pd.read_csv(csv_path)

        if "description" not in df.columns:
            return {"error": "CSV must contain 'description' column"}
        
        print("📊 Rows before cleaning:", len(df))

        df.dropna(subset=["description"], inplace=True)
        cleanedText = df["description"].apply(clean_text)
        print('cleanedText:', cleanedText)
        X_test = embedder.encode(
            cleanedText.tolist(),
            show_progress_bar=True
        )
        predictions = knn.predict(X_test)

        df["category"] = predictions
        output_file = "test_with_predicted_categories.csv"
        df.to_csv(output_file, index=False)

        print(f"✅ Output written to {output_file}")

        return {
            "message": "File processed successfully",
            "rows_processed": len(df),
            "output_file": output_file
        }

    except Exception as e:
        return {"error": f"Failed to process file: {str(e)}"}
