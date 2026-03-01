from fastapi import APIRouter

router = APIRouter()

@router.post("/login")
def login():
    return {"message": "Login successful - placeholder"}

@router.post("/register")
def register():
    return {"message": "Registration successful - placeholder"}
