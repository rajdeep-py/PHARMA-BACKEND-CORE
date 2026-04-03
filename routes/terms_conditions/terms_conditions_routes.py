
from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from db import get_db
from models.terms_conditions.terms_conditions_models import TermsConditions
from services.terms_conditions.terms_conditions_id_generator import generate_term_condition_id


router = APIRouter(prefix="/terms-conditions", tags=["Terms & Conditions"])


class TermsConditionsCreate(BaseModel):
	# Terms & Conditions header/title
	term_condition_header: str
	# Terms & Conditions description/body text
	term_condition_description: str


class TermsConditionsUpdate(BaseModel):
	# Optional new header/title
	term_condition_header: Optional[str] = None
	# Optional new description/body text
	term_condition_description: Optional[str] = None


class TermsConditionsOut(BaseModel):
	model_config = ConfigDict(from_attributes=True)

	# Unique primary ID (TERM + timestamp)
	term_condition_id: str
	# Header/title
	term_condition_header: str
	# Description/body
	term_condition_description: str
	# Created timestamp
	created_at: datetime
	# Updated timestamp
	updated_at: datetime


@router.post("/create", response_model=TermsConditionsOut, status_code=status.HTTP_201_CREATED)
def create_terms_conditions(payload: TermsConditionsCreate, db: Session = Depends(get_db)):
	# API: Create a new Terms & Conditions row
	term_id = generate_term_condition_id()
	# Create ORM object with generated ID
	obj = TermsConditions(
		term_condition_id=term_id,
		term_condition_header=payload.term_condition_header,
		term_condition_description=payload.term_condition_description,
	)
	# Persist to DB
	db.add(obj)
	db.commit()
	db.refresh(obj)
	# Return created row
	return obj


@router.get("/get-all", response_model=List[TermsConditionsOut])
def get_all_terms_conditions(db: Session = Depends(get_db)):
	# API: Get all Terms & Conditions rows (latest first)
	return db.query(TermsConditions).order_by(TermsConditions.created_at.desc()).all()


@router.get("/get-by/{term_condition_id}", response_model=TermsConditionsOut)
def get_terms_conditions_by_id(term_condition_id: str, db: Session = Depends(get_db)):
	# API: Get Terms & Conditions row by ID
	obj = (
		db.query(TermsConditions)
		.filter(TermsConditions.term_condition_id == term_condition_id)
		.first()
	)
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Terms & Conditions not found")
	# Return found row
	return obj


@router.put("/update-by/{term_condition_id}", response_model=TermsConditionsOut)
def update_terms_conditions_by_id(
	term_condition_id: str, payload: TermsConditionsUpdate, db: Session = Depends(get_db)
):
	# API: Update Terms & Conditions row by ID
	obj = (
		db.query(TermsConditions)
		.filter(TermsConditions.term_condition_id == term_condition_id)
		.first()
	)
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Terms & Conditions not found")

	if payload.term_condition_header is not None:
		obj.term_condition_header = payload.term_condition_header
	if payload.term_condition_description is not None:
		obj.term_condition_description = payload.term_condition_description

	db.add(obj)
	db.commit()
	db.refresh(obj)
	# Return updated row
	return obj


@router.delete("/delete-by/{term_condition_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_terms_conditions_by_id(term_condition_id: str, db: Session = Depends(get_db)):
	# API: Delete Terms & Conditions row by ID
	obj = (
		db.query(TermsConditions)
		.filter(TermsConditions.term_condition_id == term_condition_id)
		.first()
	)
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Terms & Conditions not found")
	# Delete and commit
	db.delete(obj)
	db.commit()
	# 204 No Content
	return None

