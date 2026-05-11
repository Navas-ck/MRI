from fastapi import FastAPI, UploadFile, Depends, HTTPException, status
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import shutil, os, cv2
import numpy as np

from app.utils.preprocess import preprocess
from app.model.predict import predict
from app.model.gradcam import generate_heatmap
from app.llm.report import generate_report
from app.routes.auth import router as auth_router
from app.routes.scan import router as scan_router
from app.auth.dependencies import get_current_user
from app.models.database import SessionLocal, ScanHistory

app = FastAPI(title="Brain MRI Disease Detection API", version="2.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

# Include routers
app.include_router(auth_router)
app.include_router(scan_router)

@app.get("/", response_class=HTMLResponse)
def home():
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/login", response_class=HTMLResponse)
def login_page():
    with open("frontend/login.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/register", response_class=HTMLResponse)
def register_page():
    with open("frontend/register.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard_page():
    with open("frontend/dashboard.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/profile", response_class=HTMLResponse)
def profile_page():
    with open("frontend/profile.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/predict")
async def analyze_mri(file: UploadFile, current_user = Depends(get_current_user)):
    img_path = f"temp_{file.filename}"

    with open(img_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        image_tensor = preprocess(img_path)
        disease, confidence = predict(image_tensor)

        original_img = cv2.imread(img_path)
        original_img = cv2.resize(original_img, (224, 224))
        original_img = original_img / 255.0

        heatmap_path = f"static/heatmaps/{file.filename}"
        os.makedirs(os.path.dirname(heatmap_path), exist_ok=True)
        generate_heatmap(image_tensor, original_img, heatmap_path)

        report = generate_report(disease, confidence)

        # Save scan to database
        db = SessionLocal()
        scan = ScanHistory(
            user_id=current_user.id,
            disease=disease,
            confidence=confidence,
            heatmap_path=heatmap_path,
            report=report,
            filename=file.filename
        )
        db.add(scan)
        db.commit()
        db.refresh(scan)
        db.close()

        return JSONResponse({
            "scan_id": scan.id,
            "disease": disease,
            "confidence": confidence,
            "heatmap_path": heatmap_path,
            "report": report
        })
    
    finally:
        if os.path.exists(img_path):
            os.remove(img_path)

@app.get("/health")
def health_check():
    return {"status": "healthy"}
