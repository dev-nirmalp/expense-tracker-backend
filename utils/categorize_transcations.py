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
import os
import io
import joblib
from utils.text_cleaner import clean_text, clean_text_BERT


async def predict_categories(data: dict, model_data):
    try:
        print("Loading trained model...")
        print("data", data)
        knn = model_data["knn"]
        embedder_name = model_data["embedder_name"]

        embedder = SentenceTransformer(embedder_name)
        print("🤖 Loading embedder:", embedder_name)

        df = pd.DataFrame(data.get("transactions", []))

        if "Narration" not in df.columns:
            return {"error": "CSV must contain 'Narration' column"}
        
        print("📊 Rows before cleaning:", len(df))

        df.dropna(subset=["Narration"], inplace=True)

        X_test = embedder.encode(
            df["Narration"],
            show_progress_bar=True
        )
        predictions = knn.predict(X_test)

        df["category"] = predictions
        result = df.to_dict(orient='records')
        # output_file = "test_with_predicted_categories.csv"
        # df.to_csv(output_file, index=False)


        return result

    except Exception as e:
        return {"error": f"Failed to process file: {str(e)}"}
