from fastapi import FastAPI, UploadFile, File, HTTPException
import uvicorn
import PyPDF2
import os
from pathlib import Path
import shutil
from datetime import datetime

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/extract-text")
async def extract_text(file: UploadFile = File(...)):
    # File validation
    if not file.filename.endswith('.pdf'):
        raise HTTPException(400, "Only PDF files allowed")
    
    # Save file
    file_path = f"{UPLOAD_DIR}/{datetime.now().timestamp()}_{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # Extract text
        with open(file_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
        
        # Cleanup
        os.remove(file_path)
        
        if not text.strip():
            return {"error": "No text found in PDF"}
        
        return {
            "filename": file.filename,
            "text": text[:200],
            "total_chars": len(text)
        }
        
    except Exception as e:
        os.remove(file_path)
        raise HTTPException(500, str(e))

@app.get("/health")
def health():
    return {"status": "running"}

if __name__ == "__main__":
    print("\n" + "="*40)
    print("🚀 Server running at:")
    print("👉 http://localhost:8000")
    print("📚 Docs: http://localhost:8000/docs")
    print("="*40 + "\n")
    
    uvicorn.run(app, host="127.0.0.1", port=8000)