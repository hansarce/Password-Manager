from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    email : EmailStr
    password: str
    name: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):

    id: str
    email : EmailStr
    name : str
    avatar : str|None
    created_at : datetime

    class Config: 
        from_attributes = True 

class TokenResponse(BaseModel): 
    access_token: str
    token_type: str = "bearer"
    user : UserResponse

    
