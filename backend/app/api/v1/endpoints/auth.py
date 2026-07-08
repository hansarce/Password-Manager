from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.user import UserCreate, UserLogin, UserResponse, TokenResponse
from app.crud.user import get_user_by_email, create_user
from app.core.security import verify_password, create_access_token
from app.core.deps import get_current_user
from app.models.user import User


router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=TokenResponse)
def register(user_in: UserCreate, db:Session = Depends(get_db)):
    existing_user = get_user_by_email(db, user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email already exsist"
        )
    
    user = create_user(db, user_in)

    token = create_access_token(subject=user.id)

    return{
        "access_token" : token,
        "token_type" : "bearer",
        "user": user
    }

@router.post("/login", response_model=TokenResponse)
def login(user_in:UserLogin, db:Session = Depends(get_db) ):
    auth_error = HTTPException( 
        status_code = status.HTTP_401_UNAUTHORIZED,
        detail = "Invalid email and password")
   

    user = get_user_by_email(db, user_in.email)
    if not user:
        raise auth_error
    
    if not verify_password(user_in.password, user.password):
        raise auth_error

    token = create_access_token(subject=user.id)

    return{
        "access_token" : token,
        "token_type" : "bearer",
        "user" : user
    }

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
    

