from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import database
from ..models import schemas
from typing import List

router = APIRouter(
    # prefix="/testimonials",
    tags=["Testimonials"]
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[schemas.Testimonial])
def get_testimonials(db: Session = Depends(get_db)):
    testimonials = db.query(database.Testimonial).all()
    return testimonials

@router.post("/", response_model=schemas.Testimonial)
def create_testimonial(testimonial: schemas.TestimonialCreate, db: Session = Depends(get_db)):
    db_testimonial = database.Testimonial(**testimonial.model_dump())
    db.add(db_testimonial)
    db.commit()
    db.refresh(db_testimonial)
    return db_testimonial