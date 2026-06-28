from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date
from ..db import get_db
from ..models import Skill, SkillDomain, User
from ..auth.dependencies import get_current_user

router = APIRouter(prefix="/skills", tags=["skills"])


class SkillIn(BaseModel):
    name: str
    domain: SkillDomain
    proficiency: int  # 1-5
    last_used_date: Optional[date] = None


class SkillOut(SkillIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    is_active: bool


@router.get("/", response_model=list[SkillOut])
def list_skills(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Skill).filter(Skill.user_id == user.id, Skill.is_active == True).all()


@router.post("/", response_model=SkillOut, status_code=status.HTTP_201_CREATED)
def create_skill(body: SkillIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    skill = Skill(**body.model_dump(), user_id=user.id)
    db.add(skill)
    db.commit()
    db.refresh(skill)
    return skill


@router.put("/{skill_id}", response_model=SkillOut)
def update_skill(skill_id: int, body: SkillIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    skill = db.query(Skill).filter(Skill.id == skill_id, Skill.user_id == user.id).first()
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    for k, v in body.model_dump().items():
        setattr(skill, k, v)
    db.commit()
    db.refresh(skill)
    return skill


@router.delete("/{skill_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_skill(skill_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    skill = db.query(Skill).filter(Skill.id == skill_id, Skill.user_id == user.id).first()
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    skill.is_active = False
    db.commit()
