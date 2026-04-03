
from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from db import get_db
from models.privacy_policy.privacy_policy_models import PrivacyPolicy
from services.privacy_policy.privacy_policy_id_generator import generate_policy_id


router = APIRouter(prefix="/privacy-policy", tags=["Privacy Policy"])


class PrivacyPolicyCreate(BaseModel):
	# Privacy policy header/title
	policy_header: str
	# Privacy policy description/body text
	policy_description: str


class PrivacyPolicyUpdate(BaseModel):
	# Optional new header/title
	policy_header: Optional[str] = None
	# Optional new description/body text
	policy_description: Optional[str] = None


class PrivacyPolicyOut(BaseModel):
	model_config = ConfigDict(from_attributes=True)

	# Unique primary ID (POLICY + timestamp)
	policy_id: str
	# Header/title
	policy_header: str
	# Description/body
	policy_description: str
	# Created timestamp
	created_at: datetime
	# Updated timestamp
	updated_at: datetime


@router.post("/create", response_model=PrivacyPolicyOut, status_code=status.HTTP_201_CREATED)
def create_privacy_policy(payload: PrivacyPolicyCreate, db: Session = Depends(get_db)):
	# API: Create a new Privacy Policy row
	policy_id = generate_policy_id()
	# Create ORM object with generated ID
	obj = PrivacyPolicy(
		policy_id=policy_id,
		policy_header=payload.policy_header,
		policy_description=payload.policy_description,
	)
	# Persist to DB
	db.add(obj)
	db.commit()
	db.refresh(obj)
	# Return created row
	return obj


@router.get("/get-all", response_model=List[PrivacyPolicyOut])
def get_all_privacy_policies(db: Session = Depends(get_db)):
	# API: Get all Privacy Policy rows (latest first)
	return db.query(PrivacyPolicy).order_by(PrivacyPolicy.created_at.desc()).all()


@router.get("/get-by/{policy_id}", response_model=PrivacyPolicyOut)
def get_privacy_policy_by_id(policy_id: str, db: Session = Depends(get_db)):
	# API: Get Privacy Policy row by ID
	obj = db.query(PrivacyPolicy).filter(PrivacyPolicy.policy_id == policy_id).first()
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Privacy policy not found")
	# Return found row
	return obj


@router.put("/update-by/{policy_id}", response_model=PrivacyPolicyOut)
def update_privacy_policy_by_id(
	policy_id: str, payload: PrivacyPolicyUpdate, db: Session = Depends(get_db)
):
	# API: Update Privacy Policy row by ID
	obj = db.query(PrivacyPolicy).filter(PrivacyPolicy.policy_id == policy_id).first()
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Privacy policy not found")

	if payload.policy_header is not None:
		obj.policy_header = payload.policy_header
	if payload.policy_description is not None:
		obj.policy_description = payload.policy_description

	db.add(obj)
	db.commit()
	db.refresh(obj)
	# Return updated row
	return obj


@router.delete("/delete-by/{policy_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_privacy_policy_by_id(policy_id: str, db: Session = Depends(get_db)):
	# API: Delete Privacy Policy row by ID
	obj = db.query(PrivacyPolicy).filter(PrivacyPolicy.policy_id == policy_id).first()
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Privacy policy not found")
	# Delete and commit
	db.delete(obj)
	db.commit()
	# 204 No Content
	return None

