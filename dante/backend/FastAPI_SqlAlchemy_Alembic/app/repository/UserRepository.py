from sqlalchemy.orm import Session
from app.model.User import User

class UserRepository:
    @staticmethod
    def create(db: Session,username:str, password:str):
        user = User(username=username,password=password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def get(db: Session,username:str):
        return db.query(User).filter(User.username == username).first()

