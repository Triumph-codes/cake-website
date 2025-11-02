from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from .. import database
from ..models import schemas
from typing import List
import shutil
import os

router = APIRouter(
    # prefix="/gallery",
    tags=["Gallery"]
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[schemas.CelebrationImage])
def get_gallery_images(db: Session = Depends(get_db)):
    images = db.query(database.CelebrationImage).all()
    return images

@router.post("/", response_model=schemas.CelebrationImage)
async def create_gallery_image(
    description: str,
    media_type: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Save file
    file_location = f"static/uploads/{file.filename}"
    os.makedirs(os.path.dirname(file_location), exist_ok=True)
    
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    db_image = database.CelebrationImage(
        media_url=f"/{file_location}",
        description=description,
        media_type=media_type
    )
    db.add(db_image)
    db.commit()
    db.refresh(db_image)
    return db_image