from sqlalchemy import create_engine, Column, Integer, String, Text, DECIMAL, Date, Enum, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base

# Replace with your actual MySQL credentials
DATABASE_URL = "mysql+pymysql://root:my_secret_password@localhost:3306/cake_website" 

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Define the data models for each table in your database
class Cake(Base):
    __tablename__ = "cakes"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    price = Column(DECIMAL(10, 2), nullable=False)
    description = Column(Text)
    image_url = Column(String(255))
    flavors = Column(String(255))
    fondants = Column(String(255))
    fillings = Column(String(255))

class Testimonial(Base):
    __tablename__ = "testimonials"

    id = Column(Integer, primary_key=True, index=True)
    author_name = Column(String(255), nullable=False)
    testimonial_text = Column(Text, nullable=False)

class BlogPost(Base):
    __tablename__ = "blog_posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    publication_date = Column(Date)

class CelebrationImage(Base):
    __tablename__ = "celebration_gallery"
    
    id = Column(Integer, primary_key=True, index=True)
    media_url = Column(String(255), nullable=False)
    description = Column(Text)
    media_type = Column(Enum('image', 'video'), nullable=False)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    hashed_password = Column(String(255))

def create_tables():
    # Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("Database tables dropped and recreated successfully.")

create_tables()  # Call this function to create tables when the module is run