from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from . import database
from .routers import cakes, users, checkout, blog, testimonials, gallery

# Define a lifespan context manager to handle startup and shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    print("Application startup...")
    database.create_tables()
    print("Database tables created!")
    yield
    # Shutdown logic (optional for this project)
    print("Application shutdown...")

# Initialize the FastAPI application with the lifespan context manager
app = FastAPI(lifespan=lifespan)

origins = [
    "http://127.0.0.1:8000",
    "http://localhost:8000",
    "http://127.0.0.1:8001",
    "http://localhost:8001"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the static files directory to serve images, CSS, and JS
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include the new routers here
app.include_router(cakes.router, prefix="/cakes")
app.include_router(users.router, prefix="/users")
app.include_router(checkout.router, prefix="/checkout")
app.include_router(blog.router, prefix="/api/blog")
app.include_router(testimonials.router, prefix="/api/testimonials")
app.include_router(gallery.router, prefix="/api/gallery")


# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the Cake Website API! Please visit /docs for the API documentation."}