
from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from db import get_db
from models.about_us.about_us_models import AboutUs
from services.about_us.about_us_id_generator import generate_about_us_id


router = APIRouter(prefix="/about-us", tags=["About Us"])


class AboutUsCreate(BaseModel):
	# Company name
	company_name: str
	# Company tagline
	company_tagline: str
	# Company description
	company_description: str
	# Primary phone number
	phone_no: str
	# Alternative phone number
	alternative_phone_no: Optional[str] = None
	# Company email
	email: str
	# Company address
	address: str
	# Company website
	website: Optional[str] = None
	# Director message
	director_message: Optional[str] = None
	# Director name
	director_name: Optional[str] = None


class AboutUsUpdate(BaseModel):
	# Optional company name
	company_name: Optional[str] = None
	# Optional company tagline
	company_tagline: Optional[str] = None
	# Optional company description
	company_description: Optional[str] = None
	# Optional primary phone number
	phone_no: Optional[str] = None
	# Optional alternative phone number
	alternative_phone_no: Optional[str] = None
	# Optional company email
	email: Optional[str] = None
	# Optional company address
	address: Optional[str] = None
	# Optional company website
	website: Optional[str] = None
	# Optional director message
	director_message: Optional[str] = None
	# Optional director name
	director_name: Optional[str] = None


class AboutUsOut(BaseModel):
	model_config = ConfigDict(from_attributes=True)

	# Unique primary ID (ABOUT + timestamp)
	about_us_id: str
	# Company name
	company_name: str
	# Company tagline
	company_tagline: str
	# Company description
	company_description: str
	# Primary phone number
	phone_no: str
	# Alternative phone number
	alternative_phone_no: Optional[str] = None
	# Company email
	email: str
	# Company address
	address: str
	# Company website
	website: Optional[str] = None
	# Director message
	director_message: Optional[str] = None
	# Director name
	director_name: Optional[str] = None
	# Created timestamp
	created_at: datetime
	# Updated timestamp
	updated_at: datetime


@router.post("/create", response_model=AboutUsOut, status_code=status.HTTP_201_CREATED)
def create_about_us(payload: AboutUsCreate, db: Session = Depends(get_db)):
	# API: Create a new About Us row
	about_us_id = generate_about_us_id()
	# Create ORM object with generated ID
	obj = AboutUs(
		about_us_id=about_us_id,
		company_name=payload.company_name,
		company_tagline=payload.company_tagline,
		company_description=payload.company_description,
		phone_no=payload.phone_no,
		alternative_phone_no=payload.alternative_phone_no,
		email=payload.email,
		address=payload.address,
		website=payload.website,
		director_message=payload.director_message,
		director_name=payload.director_name,
	)
	# Persist to DB
	db.add(obj)
	db.commit()
	db.refresh(obj)
	# Return created row
	return obj


@router.get("/get-all", response_model=List[AboutUsOut])
def get_all_about_us(db: Session = Depends(get_db)):
	# API: Get all About Us rows (latest first)
	return db.query(AboutUs).order_by(AboutUs.created_at.desc()).all()


@router.put("/update-by/{about_us_id}", response_model=AboutUsOut)
def update_about_us_by_id(about_us_id: str, payload: AboutUsUpdate, db: Session = Depends(get_db)):
	# API: Update About Us row by ID
	obj = db.query(AboutUs).filter(AboutUs.about_us_id == about_us_id).first()
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="About Us not found")

	# Apply only provided fields
	for field_name, value in payload.model_dump(exclude_unset=True).items():
		setattr(obj, field_name, value)

	# Persist changes
	db.add(obj)
	db.commit()
	db.refresh(obj)
	# Return updated row
	return obj


@router.delete("/delete-by/{about_us_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_about_us_by_id(about_us_id: str, db: Session = Depends(get_db)):
	# API: Delete About Us row by ID
	obj = db.query(AboutUs).filter(AboutUs.about_us_id == about_us_id).first()
	if not obj:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="About Us not found")
	# Delete and commit
	db.delete(obj)
	db.commit()
	# 204 No Content
	return None

