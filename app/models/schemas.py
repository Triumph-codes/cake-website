from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List
from datetime import date

# Schemas for Cakes
class CakeBase(BaseModel):
    name: str = Field(min_length=1)
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    flavors: str = Field(min_length=1)
    fondants: str = Field(min_length=1)
    fillings: str = Field(min_length=1)

class CakeCreate(CakeBase):
    pass

class CakeUpdate(BaseModel):
    name: str | None = None
    description: Optional[str] = None
    price: float | None = None
    image_url: str | None = None

class CartItem(BaseModel):
    cake_id: int
    quantity: int
    specifications: Optional[str] = None
    selected_flavor: Optional[str] = None
    selected_fondant: Optional[str] = None
    selected_filling: Optional[str] = None

class Cart(BaseModel):
    items: List[CartItem]

class Cake(CakeBase):
    id: int

    class Config:
        from_attributes = True

# Schemas for Blog Posts
class BlogPostBase(BaseModel):
    title: str
    content: str
    publication_date: Optional[date] = None

class BlogPostCreate(BlogPostBase):
    pass

class BlogPost(BlogPostBase):
    id: int
    
    class Config:
        from_attributes = True

# Schemas for Testimonials
class TestimonialBase(BaseModel):
    author_name: str
    testimonial_text: str

class TestimonialCreate(TestimonialBase):
    pass

class Testimonial(TestimonialBase):
    id: int

    class Config:
        from_attributes = True

# Schemas for Celebration Gallery
class CelebrationImageBase(BaseModel):
    media_url: str
    description: Optional[str] = None
    media_type: str

class CelebrationImageCreate(CelebrationImageBase):
    pass

class CelebrationImage(CelebrationImageBase):
    id: int

    class Config:
        from_attributes = True

# Schemas for Users and Authentication
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        from_attributes = True
        
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None
