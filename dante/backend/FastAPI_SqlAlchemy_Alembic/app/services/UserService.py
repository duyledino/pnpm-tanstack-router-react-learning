from fastapi import HTTPException

from app.config.security import hash_password, create_access_token,verify_password
from app.repository.UserRepository import UserRepository
from sqlalchemy.orm import Session

class UserService:
    def create(db: Session, username: str, password: str,confirmPassword:str):
        if username == "":
            raise HTTPException(status_code=400, detail="Username is required")
        if password == "" or confirmPassword == "":
            raise HTTPException(status_code=400, detail="Password is required")
        if password != confirmPassword:
            raise HTTPException(status_code=400, detail="Password and Confirm Password don't match")
        hashed_password = hash_password(password)
        return UserRepository.create(db, username, hashed_password)

    def get(db: Session, username: str):
        return UserRepository.get(db, username=username)

    def login(db: Session, username: str, password: str):
        user = UserRepository.get(db, username=username)
        if user is None:
            raise HTTPException(status_code=400, detail="User not found")

        if not verify_password(password,user.password):
            raise HTTPException(status_code=400, detail="Incorrect password")
        access_token=create_access_token(user.id,user.username)
        return access_token
