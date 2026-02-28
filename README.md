# PDF Text Extractor API

A simple FastAPI-based REST API that extracts text from PDF files and returns JSON response.

## Features
- PDF file validation
- Extract first 200 characters from PDF
- Handle empty/corrupted PDF files
- Password protected PDF detection
- 10MB file size limit
- Automatic file cleanup
- Interactive API docs

## Tech Stack
- Python 3.8+
- FastAPI
- PyPDF2 / pdfplumber

## Installation

1. **Clone repository**
```bash
git clone <your-repo-url>
cd pdf-text-extractor
Create virtual environment

bash
# Windows
python -m venv venv
venv\Scripts\activate

bash
pip install -r requirements.txt
Run server

bash
python main.py
Server runs at http://localhost:8000

API Endpoints
POST /api/extract-pdf-text
Upload PDF and extract text.

Request: multipart/form-data with file field

Success Response (200):

json
{
    "success": true,
    "data": {
        "filename": "doc.pdf",
        "extractedText": "First 200 chars...",
        "fullLength": 1500,
        "message": "Success"
    }
}
Error Response (400):

json
{
    "success": false,
    "error": "Error message"
}
GET /api/health
Health check endpoint.

Testing
Swagger UI
Open http://localhost:8000/docs

cURL
bash
# Health check
curl http://localhost:8000/api/health

# Upload PDF
curl -X POST http://localhost:8000/api/extract-pdf-text -F "file=@test.pdf"
Python
python
import requests
response = requests.post(
    "http://localhost:8000/api/extract-pdf-text",
    files={"file": open("file.pdf", "rb")}
)
print(response.json())
Error Handling
Error	Status	Description
No file	400	No PDF uploaded
Invalid file	400	Not a PDF file
Empty file	400	PDF is empty
File too large	400	>10MB
Password protected	400	PDF is encrypted
No text	400	No text extracted
Project Structure
text
pdf-text-extractor/
├── main.py           # Main application
├── requirements.txt  # Dependencies
├── README.md        # Documentation
└── uploads/         # Temp file storage
Dependencies
text
fastapi==0.104.1
uvicorn==0.24.0
python-multipart==0.0.6
pypdf2==3.0.1
pdfplumber==0.10.3
aiofiles==23.2.1
Quick Start (3 Steps)
bash
# 1. Setup
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 2. Install
pip install -r requirements.txt

# 3. Run
python main.py
Notes
Files auto-delete after processing

Only first 200 characters extracted

Max file size: 10MB

Scanned PDFs won't work