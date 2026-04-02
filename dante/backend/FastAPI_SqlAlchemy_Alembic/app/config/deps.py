from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials

from app.config.security import verify_token
from app.db.deps import get_db
from app.repository.UserRepository import UserRepository

security = HTTPBearer()

def get_current_user(credential:HTTPAuthorizationCredentials = Depends(security), db = Depends(get_db)):
    token = credential.credentials
    print("token:",token)
    username = verify_token(token)
    print("username: ",username)
    if username is None:
        raise HTTPException(status_code=401,detail="Invalid credentials")
    user = UserRepository.get(db, username=username)
    if user is None:
        raise HTTPException(status_code=401,detail="User not found")
    return user