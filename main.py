from fastapi import FastAPI, UploadFile, File
from pathlib import Path
import shutil

app = FastAPI()

# uploads klasörünü otomatik oluştur
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "AI Interview Platform API"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/upload-cv")
async def upload_cv(file: UploadFile = File(...)):
    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "CV uploaded successfully",
        "filename": file.filename,
        "saved_to": str(file_path)
    }