from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import database
from ..models import schemas
from typing import List

router = APIRouter(
    # prefix="/blog",
    tags=["Blog"]
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/posts", response_model=List[schemas.BlogPost])
def get_blog_posts(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    posts = db.query(database.BlogPost).offset(skip).limit(limit).all()
    return posts

@router.get("/posts/{post_id}", response_model=schemas.BlogPost)
def get_blog_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(database.BlogPost).filter(database.BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return post

@router.post("/posts", response_model=schemas.BlogPost)
def create_blog_post(post: schemas.BlogPostCreate, db: Session = Depends(get_db)):
    db_post = database.BlogPost(**post.model_dump())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post