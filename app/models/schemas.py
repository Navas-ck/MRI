from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class UserRegister(BaseModel):
    username: str
    email: str
    full_name: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class ScanHistoryCreate(BaseModel):
    disease: str
    confidence: float
    heatmap_path: str
    report: str
    filename: str

class ScanHistoryResponse(BaseModel):
    id: int
    disease: str
    confidence: float
    heatmap_path: str
    report: str
    filename: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class DashboardResponse(BaseModel):
    total_scans: int
    scans: List[ScanHistoryResponse]
