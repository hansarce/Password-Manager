from pydantic import BaseModel
from datetime import datetime
from typing import Optional

def RecoveryCodeCreate(BaseModel):
    code_index: int
    code: str

def RecoveryCodeResponse(BaseModel):
    id: str
    code_index: int
    code: str

    class Config:
        from_attribute = True 

def SecurityCodeCreate(BaseModel):
    service_name: Optional[str]|None
    email: Optional[str] = None
    category: Optional[str] = None
    icon_url: Optional[str] = None
    recovery_codes: Optional[list[RecoveryCodeCreate]] = None

class SecurityCodeUpdate(BaseModel):
    service_name: Optional[str] = None
    email: Optional[str] = None
    category: Optional[str] = None
    icon_url: Optional[str] = None
    recovery_codes: Optional[list[RecoveryCodeCreate]] = None

def SecurityCodeResponse(BaseModel):
    id: str
    service_name: Optional[str]|None
    email: Optional[str] = None
    category: Optional[str] = None
    icon_url: Optional[str] = None
    recovery_codes: list[RecoveryCodeCreate]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attribute = True


    