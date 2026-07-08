from datetime import datetime, timedelta, timezone
from typing import Any
from jose import JWTError, jwt
from passlib.context import CryptContext
from cryptography.fernet import Fernet
import base64
import hashlib
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(plain_password: str) -> str: 
    return pwd_context.hash(plain_password)

def verify_password(plain_password: str, hashed_password: str) -> bool: 
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(subject: str)->str: 
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    payload = {
        "sub":  str(subject), 
        "exp":  expire }
    
    return jwt.encode(
        payload, 
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )
    
def decode_access_token(token: str) -> str |None:
    try: 

        payload = jwt.encode(
            token, 
            settings.SECRET_KEY,
            algorithm=[settings.ALGORITHM]
        )

        user_id: str = payload.get("sub")
        if user_id is None:
            return None
        return user_id
    except JWTError:
        return None
    

def get_fernet() -> Fernet:
    key_bytes = hashlib.sha256(
        settings.ENCRYPTION_KEY.encode()
    ).digest()

    fernet_key = base64.urlsafe_b64encode(key_bytes)
    return Fernet(fernet_key)

def encrypt_data(plain_text: str) -> str: 
    f = get_fernet()
    return f.encrypt(plain_text.encode()).decode() 

def decrypt_data(encrypted_text:str) -> str: 
    f = get_fernet()
    return f.decrypt(encrypted_text.encode()).decode()


    
    
