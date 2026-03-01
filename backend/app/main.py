from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from app.core.config import settings
from app.core.db import engine
from app.api.v1 import projects, auth

app = FastAPI(
    title="Edunyx AI Video Platform",
    description="Scalable AI Video Generation for Educational Content",
    version="0.1.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(projects.router, prefix="/api/v1/projects", tags=["Projects"])

@app.get("/")
async def root():
    return {"message": "Welcome to Edunyx AI Video Platform API"}

@app.on_event("startup")
def on_startup():
    # create_all(engine)  # Handled by Alembic in production
    pass
