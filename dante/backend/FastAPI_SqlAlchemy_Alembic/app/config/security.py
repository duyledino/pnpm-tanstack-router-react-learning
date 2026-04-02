import jwt
from jwt import encode, decode
from app.config.settings import settings
from bcrypt import hashpw,gensalt,checkpw
from datetime import datetime,timedelta
from fastapi import HTTPException

SECRET_KEY = settings.SECRET
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 15

def hash_password(password:str):
    return hashpw(password.encode("utf-8"), gensalt()).decode("utf-8")

def verify_password(plain_password:str,hashed_password:str):
    return checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))

def create_access_token(id:str, username:str):
    payload = {
        "sub":str(id),
        "username":username,
        "exp":(datetime.utcnow() + timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)),
    }

    access_token = encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return access_token

def verify_token(token:str):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        print("payload:",payload)
        if payload is None:
            raise HTTPException(status_code=401,detail="Invalid Credentials")
        username: str = payload.get("username")
        return username
    # except Exception as e:
    #     print("JWT ERROR:", str(e))  # 👈 ADD THIS
    #     raise HTTPException(status_code=401, detail="Invalid Credentials")
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401,detail="Invalid Credentials")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401,detail="Invalid Credentials")
