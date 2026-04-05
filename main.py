from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from db import engine, Base, get_db
import models
from pydantic import BaseModel

# Initialize DB Check (Create tables if they don't exist)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Real Estate Scanner API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Pydantic Schema ---
class PropertyResponse(BaseModel):
    id: int
    portal_id: str
    url: str
    title: str
    price_usd: float
    neighborhood: str = None
    size_m2: float = None
    image_url: str = None
    needs_renovation: bool
    is_direct_owner: bool
    contact_phone: str = None
    status: str
    
    class Config:
        from_attributes = True

@app.get("/leads", response_model=List[PropertyResponse])
def get_leads(db: Session = Depends(get_db), limit: int = 20, status: str = None):
    query = db.query(models.Property).filter(
        models.Property.is_direct_owner == True,
        models.Property.needs_renovation == True,
        models.Property.price_usd <= 60000
    )
    if status:
        query = query.filter(models.Property.status == status)
        
    return query.order_by(models.Property.created_at.desc()).limit(limit).all()

@app.put("/leads/{lead_id}/status")
def update_lead_status(lead_id: int, new_status: str, db: Session = Depends(get_db)):
    prop = db.query(models.Property).filter(models.Property.id == lead_id).first()
    if not prop:
        raise HTTPException(status_code=404, detail="Lead not found")
        
    valid_statuses = ["Nuevo", "Contactado", "Propuesta A", "Propuesta B", "Negociando", "Descartado"]
    if new_status not in valid_statuses:
        raise HTTPException(status_code=400, detail="Invalid Status")
        
    prop.status = new_status
    db.commit()
    return {"message": "Status updated successfully"}

@app.post("/scan/trigger")
def trigger_scan():
    # In a real app this pushes a task to Celery / BackgroundTasks
    return {"status": "success", "message": "Scraper job queued."}
