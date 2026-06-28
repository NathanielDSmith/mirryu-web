from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date
from ..db import get_db
from ..models import Certification, User
from ..auth.dependencies import get_current_user

router = APIRouter(prefix="/certifications", tags=["certifications"])


class CertIn(BaseModel):
    name: str
    issuer: Optional[str] = None
    issued_date: Optional[date] = None
    expiry_date: Optional[date] = None
    credential_url: Optional[str] = None


class CertOut(CertIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    is_active: bool


@router.get("/", response_model=list[CertOut])
def list_certs(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Certification).filter(Certification.user_id == user.id, Certification.is_active == True).all()


@router.post("/", response_model=CertOut, status_code=status.HTTP_201_CREATED)
def create_cert(body: CertIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    cert = Certification(**body.model_dump(), user_id=user.id)
    db.add(cert)
    db.commit()
    db.refresh(cert)
    return cert


@router.put("/{cert_id}", response_model=CertOut)
def update_cert(cert_id: int, body: CertIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    cert = db.query(Certification).filter(Certification.id == cert_id, Certification.user_id == user.id).first()
    if not cert:
        raise HTTPException(status_code=404, detail="Certification not found")
    for k, v in body.model_dump().items():
        setattr(cert, k, v)
    db.commit()
    db.refresh(cert)
    return cert


@router.delete("/{cert_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cert(cert_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    cert = db.query(Certification).filter(Certification.id == cert_id, Certification.user_id == user.id).first()
    if not cert:
        raise HTTPException(status_code=404, detail="Certification not found")
    cert.is_active = False
    db.commit()
