from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import database
from ..models import schemas
from urllib.parse import quote
from decimal import Decimal
from typing import Annotated  

from .users import get_current_user

# Initialize the API router
router = APIRouter(
    # prefix="/cakes",
    tags=["Cakes"]
)

# Dependency to get a database session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Endpoint to get all cakes
@router.get("", response_model=list[schemas.Cake])
def get_cakes(db: Session = Depends(get_db)):
    cakes = db.query(database.Cake).all()
    if not cakes:
        raise HTTPException(status_code=404, detail="No cakes found")
    return cakes


# Endpoint to get a single cake by ID
@router.get("/{cake_id}", response_model=schemas.Cake)
def get_cake(cake_id: int, db: Session = Depends(get_db)):
    cake = db.query(database.Cake).filter(database.Cake.id == cake_id).first()
    if not cake:
        raise HTTPException(status_code=404, detail="Cake not found")
    return cake


# Endpoint to create a new cake (now protected)
@router.post("/", response_model=schemas.Cake, status_code=status.HTTP_201_CREATED)
def create_cake(
    cake: schemas.CakeCreate,
    current_user: Annotated[schemas.User, Depends(lambda: get_current_user)],
    db: Session = Depends(get_db)
):
    db_cake = database.Cake(**cake.model_dump())
    db.add(db_cake)
    db.commit()
    db.refresh(db_cake)
    return db_cake

# Endpoint to update a cake by ID (now protected)
@router.put("/{cake_id}", response_model=schemas.Cake)
def update_cake(
    cake_id: int, 
    cake_update: schemas.CakeUpdate, 
    current_user: Annotated[schemas.User, Depends(get_current_user)],
    db: Session = Depends(get_db)
):
    db_cake = db.query(database.Cake).filter(database.Cake.id == cake_id).first()
    if not db_cake:
        raise HTTPException(status_code=404, detail="Cake not found")

    for key, value in cake_update.model_dump(exclude_unset=True).items():
        setattr(db_cake, key, value)
    
    db.commit()
    db.refresh(db_cake)
    return db_cake

# Endpoint to delete a cake by ID (now protected)
@router.delete("/{cake_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cake(
    cake_id: int,  
    current_user: Annotated[schemas.User, Depends(get_current_user)],
    db: Session = Depends(get_db)
):
    db_cake = db.query(database.Cake).filter(database.Cake.id == cake_id).first()
    if not db_cake:
        raise HTTPException(status_code=404, detail="Cake not found")
    db.delete(db_cake)
    db.commit()
    return {"message": "Cake deleted successfully."}