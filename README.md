# Expense Tracker Backend API

A FastAPI-based backend service for processing and categorizing expense transactions using BERT embeddings and cosine similarity.

## Features

- **CSV Processing**: Upload and process CSV files containing transaction narrations
- **XLS/XLSX Processing**: Upload Excel files to extract transaction narrations
- **AI-Powered Categorization**: Uses BERT embeddings to categorize expenses based on similarity
- **RESTful API**: Easy-to-use endpoints for file processing

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd /home/nirmal/projects/expense-tracker-backend
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Linux/Mac
   # or
   # venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Starting the Server

### Method 1: Using Uvicorn (Recommended)

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Options:
- `--reload`: Auto-reload on code changes (for development)
- `--host 0.0.0.0`: Makes server accessible from all network interfaces
- `--port 8000`: Specify port (default is 8000)

### Method 2: Using Python directly

```bash
python main.py
```

This will automatically start the Uvicorn server with auto-reload enabled.

The server will start at: **http://localhost:8000**

## Project Structure

The application is now organized with a modular structure:

- **`main.py`**: FastAPI application entry point with router configuration
- **`routes/`**: Contains all API endpoint definitions
  - **`file_upload.py`**: Handles CSV and Excel file uploads with BERT processing
- **`utils/`**: Utility functions and helpers
- **`model/`**: Machine learning models and training scripts

This structure makes the codebase more maintainable and easier to extend with new features.

## API Endpoints

### 1. Upload CSV File (`/api/upload-csv/`)

Processes a CSV file (`sample.csv`) and categorizes transactions in `test.csv`.

**Endpoint**: `POST /api/upload-csv/`

**Request**:
```bash
curl -X POST http://localhost:8000/api/upload-csv/
```

**Expected Files**:
- `sample.csv`: Training data with columns `Narration` and `category`
- `test.csv`: Test data with column `Narration`

**Response**:
```json
{
  "message": "File processed successfully",
  "rows_processed": 85,
  "output_file": "test_with_matched_categories.csv"
}
```

**Output**: Creates `test_with_matched_categories.csv` with categorized transactions.

---

### 2. Upload XLS/XLSX File (`/api/upload-xls/`)

Uploads an Excel file, extracts narrations, and saves to `testdata.csv`.

**Endpoint**: `POST /api/upload-xls/`

**Request using cURL**:
```bash
curl -X POST \
  http://localhost:8000/api/upload-xls/ \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/your/file.xlsx"
```

**Request using Python**:
```python
import requests

url = "http://localhost:8000/api/upload-xls/"
files = {"file": open("your_file.xlsx", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

**Request using JavaScript (Fetch API)**:
```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('http://localhost:8000/api/upload-xls/', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

**Excel File Requirements**:
- File format: `.xls` or `.xlsx`
- Must contain a column named `Narration`

**Response**:
```json
{
  "message": "File processed successfully",
  "filename": "transactions.xlsx",
  "rows_extracted": 85,
  "output_file": "testdata.csv",
  "sample_narrations": [
    "UPI-GROWW INVEST TECH PV-GROWWNBT...",
    "UPI-HSB KK NAGAR NEW 1-PAYTM...",
    "..."
  ]
}
```

**Output**: Creates `testdata.csv` with columns:
- `Narration`: Extracted transaction narrations
- `category`: Empty (to be filled later)

---

## API Documentation

Once the server is running, you can access:

- **Interactive API Docs (Swagger UI)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc

These provide interactive documentation where you can:
- View all available endpoints
- Test API calls directly from your browser
- See request/response schemas

## Testing the XLS Upload Endpoint

### Using the Swagger UI (Easiest Method)

1. Start the server
2. Open http://localhost:8000/docs in your browser
3. Find the `POST /api/upload-xls/` endpoint
4. Click "Try it out"
5. Click "Choose File" and select your Excel file
6. Click "Execute"
7. View the response below

### Using Postman

1. Create a new POST request to `http://localhost:8000/api/upload-xls/`
2. Go to "Body" tab
3. Select "form-data"
4. Add a key named `file` and set type to "File"
5. Upload your Excel file
6. Send the request

### Using cURL

```bash
curl -X POST \
  http://localhost:8000/api/upload-xls/ \
  -F "file=@transactions.xlsx"
```

## File Structure

```
expense-tracker-backend/
├── main.py                          # Main FastAPI application with router setup
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── sample.csv                       # Training data with categories
├── test.csv                         # Test data to be categorized
├── testdata.csv                     # Output from /api/upload-xls/ endpoint
├── test_with_matched_categories.csv # Output from /api/upload-csv/ endpoint
├── routes/                          # API routes directory
│   ├── __init__.py                  # Routes package initialization
│   └── file_upload.py               # File upload endpoints and processing logic
├── model/
│   ├── knn_bert_model.pkl
│   ├── nb_model.pkl
│   ├── train_model.py
│   └── training_data.csv
└── utils/
    ├── __init__.py
    └── text_cleaner.py
```

## How It Works

### Text Cleaning Process
1. Converts text to lowercase
2. Removes special characters, URLs, and numbers
3. Tokenizes the text
4. Removes "UPI" prefix if present

### Categorization Process (CSV Upload)
1. Reads training data from `sample.csv`
2. Cleans narrations using BERT preprocessing
3. Generates BERT embeddings for training data
4. Processes test data from `test.csv`
5. Calculates cosine similarity between test and training embeddings
6. Assigns categories based on most similar training examples

### XLS Processing
1. Accepts uploaded Excel file
2. Validates file format and structure
3. Extracts the `Narration` column
4. Creates a new CSV with narrations and empty category column
5. Saves to `testdata.csv`

## Error Handling

The API returns helpful error messages for common issues:

- **Invalid file format**: "File must be in XLS or XLSX format"
- **Missing column**: "Excel file must contain 'Narration' column"
- **Processing errors**: Detailed error messages with stack traces

## Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn main:app --port 8001
```

### Module Not Found
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### NLTK Data Not Found
```bash
python -c "import nltk; nltk.download('punkt')"
```

## Development

To run in development mode with auto-reload:
```bash
uvicorn main:app --reload
```

## Production Deployment

For production, use Gunicorn with Uvicorn workers:
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## License

This project is for educational purposes.
