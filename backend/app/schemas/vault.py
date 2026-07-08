from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VaultItemCreate(BaseModel):
    service_name: str
    website_url: Optional[str] = None
    username: str
    password: str
    category: str = "personal"
    icon: Optional[str] = None
    notes: Optional[str] = None

class VaultItemUpdate(BaseModel):
    service_name: Optional[str] = None
    website_url: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    category: Optional[str] = None
    icon: Optional[str] = None
    notes: Optional[str] = None

class VaultItemResponse(BaseModel):
    id: str
    service_name: str
    website_url: Optional[str]
    username: str
    password: str           
    category: str
    icon_url: Optional[str]
    notes: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        
class VaultListResponse(BaseModel):
    items: list[VaultItemResponse]
    total: int