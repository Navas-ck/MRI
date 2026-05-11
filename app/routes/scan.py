from fastapi import APIRouter, HTTPException, Depends, status, UploadFile
from sqlalchemy.orm import Session
from app.models.database import SessionLocal, User, ScanHistory
from app.models.schemas import ScanHistoryResponse, DashboardResponse
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/scan", tags=["scan"])

@router.get("/history", response_model=DashboardResponse)
def get_scan_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(lambda: SessionLocal())
):
    scans = db.query(ScanHistory).filter(ScanHistory.user_id == current_user.id).all()
    
    return DashboardResponse(
        total_scans=len(scans),
        scans=scans
    )

@router.get("/history/{scan_id}", response_model=ScanHistoryResponse)
def get_scan_detail(
    scan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(lambda: SessionLocal())
):
    scan = db.query(ScanHistory).filter(
        (ScanHistory.id == scan_id) & (ScanHistory.user_id == current_user.id)
    ).first()
    
    if not scan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scan not found"
        )
    
    return scan

@router.delete("/history/{scan_id}")
def delete_scan(
    scan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(lambda: SessionLocal())
):
    scan = db.query(ScanHistory).filter(
        (ScanHistory.id == scan_id) & (ScanHistory.user_id == current_user.id)
    ).first()
    
    if not scan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scan not found"
        )
    
    db.delete(scan)
    db.commit()
    
    return {"message": "Scan deleted successfully"}

@router.post("/save")
def save_scan(
    disease: str,
    confidence: float,
    heatmap_path: str,
    report: str,
    filename: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(lambda: SessionLocal())
):
    scan = ScanHistory(
        user_id=current_user.id,
        disease=disease,
        confidence=confidence,
        heatmap_path=heatmap_path,
        report=report,
        filename=filename
    )
    
    db.add(scan)
    db.commit()
    db.refresh(scan)
    
    return ScanHistoryResponse.from_orm(scan)
