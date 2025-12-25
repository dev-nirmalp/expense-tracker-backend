import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import numpy as np 
import pandas as pd


import nltk
from nltk.tokenize import word_tokenize

from sentence_transformers import SentenceTransformer

from sklearn.metrics.pairwise import cosine_similarity

from fastapi import APIRouter, UploadFile, File
from fastapi.responses import ORJSONResponse
import joblib
import io
from utils.categorize_transcations import predict_categories
from utils.text_cleaner import clean_text, clean_text_BERT

nltk.download('punkt')

app = FastAPI(
    title="Expense Tracker API",
    description="API for processing and categorizing expense transactions",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/upload-xls/", response_class=ORJSONResponse)
async def upload_xls(file: UploadFile = File(...)):
    try:
        print("Received file:", file.filename)
        file_extension = file.filename.split('.')[-1].lower()
        if file_extension not in ['xls', 'xlsx']:
            return {"error": "File must be in XLS or XLSX format"}
        
        contents = await file.read()
        
        if file_extension == 'xlsx':
            df = pd.read_excel(io.BytesIO(contents), engine='openpyxl')
        else:
            df = pd.read_excel(io.BytesIO(contents), engine='xlrd')
        
        if "Narration" not in df.columns:
            return {
                "error": "Excel file must contain 'Narration' column",
                "columns_found": list(df.columns)
            }
        cleaned_narrations = df['Narration'].apply(clean_text)
        amount_type = np.where(df['Withdrawal Amt.'] > 0, 'debit', 'credit')
        print("Cleaned Narrations:", cleaned_narrations.tolist())
        transactions_df = pd.DataFrame({
            'Narration': cleaned_narrations,
            'category': '',
            'type': amount_type,
            'amount': np.where(df['Withdrawal Amt.'] > 0, df['Withdrawal Amt.'], df['Deposit Amt.'])
        })

        result = {
            "transactions" : transactions_df.to_dict(orient='records')
        }

        model_data = joblib.load("model/knn_bert_model.pkl")

        final_result = await predict_categories(result, model_data)        
        return final_result
        
    except Exception as e:
        return {"error": f"Failed to process file: {str(e)}"}


if __name__ == "__main__":
	print("Expense Tracker Backend is running...")

