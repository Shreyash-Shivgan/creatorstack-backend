from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.user import User
from app.models.agency import Agency
from app.schemas.user import UserCreate, UserOut
from app.schemas.auth import LoginRequest, Token
from app.core.security import hash_password, verify_password, create_access_token
from app.core.dependencies import get_db

router = APIRouter()

@router.post("/register", response_model=UserOut)
def register(data: UserCreate, db: Session = Depends(get_db)):
    agency = Agency(name=data.email.split("@")[0])
    db.add(agency)
    db.flush()

    user = User(
        email=data.email,
        hashed_password=hash_password(data.password),
        role=data.role,
        agency_id=agency.id
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=400)

    token = create_access_token({"sub": user.id})
    return {"access_token": token}
