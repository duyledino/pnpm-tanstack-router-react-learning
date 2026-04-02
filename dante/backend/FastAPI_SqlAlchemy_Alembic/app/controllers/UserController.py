from fastapi import Depends, HTTPException,APIRouter
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.services.UserService import UserService

router = APIRouter(prefix="/users",tags=["users"])

@router.post("/login")
def login(username:str,password:str,db: Session = Depends(get_db)):
    return UserService.login(db,username,password)

@router.post("/register")
def register(username:str,confirmPassword:str,password:str,db: Session = Depends(get_db)):
    return UserService.create(db,username,password,confirmPassword)