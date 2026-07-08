from fastapi import APIRouter
from app.api.v1.endpoints import auth, vault, security_codes

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth.router)
api_router.include_router(vault.router)
api_router.include_router(security_codes.router)