from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.security_code import (
    SecurityCodeCreate,
    SecurityCodeUpdate,
    SecurityCodeResponse
)
from app.crud.security_code import (
    get_security_codes,
    get_security_code,
    create_security_code,
    delete_security_code,
    decrypt_security_code
)


router = APIRouter(prefix="/codes", tags=["Security Codes"])

@router.get("/", response_model=list[SecurityCodeResponse])
def list_codes(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    codes = get_security_codes(db, current_user.id)

    return [decrypt_security_code(sc, db) for sc in codes]

@router.post("/", response_model = SecurityCodeResponse, status_code = status.HTTP_201_CREATED)
def create_code(code_id: str, current_user: User = Depends(User), db: Session = Depends(get_db)):
    sc = get_security_code(db, code_id, current_user.id)

    if not sc: 
        raise HTTPException(        
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Security code entry not found")
    
    return decrypt_security_code(sc, db)

@router.delete("/{code_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_code(code_id: str, current_user: User = Depends(get_current_user),db: Session = Depends(get_db)):
    sc = get_security_code(db, code_id, current_user.id)

    if not sc: 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Security code entry not found"
        )
    
    return delete_security_code(sc, db)


    

