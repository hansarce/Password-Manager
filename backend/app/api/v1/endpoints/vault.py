from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.vault import (
    VaultItemCreate,
    VaultItemUpdate,
    VaultItemResponse,
    VaultListResponse
)
from app.crud.vault import (
    get_vault_items,
    get_vault_item,
    create_vault_item,
    update_vault_item,
    delete_vault_item,
    decrypt_vault_item
)


router = APIRouter(prefix="/vault", tags=["Vault"])

@router.get("/", response_model=VaultListResponse)
def list_vault_items(current_user: User = Depends(get_current_user), db : Session = Depends(get_db)):
     items = get_vault_items(db, current_user.id)

     decrypted = [decrypt_vault_item(item) for item in items]

     return{
          "items" : decrypted,
          "total" : len(decrypted)
     }


@router.post("/", response_model=VaultItemUpdate)
def create_item(item_in: VaultItemCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):

    item = create_vault_item(db, item_in, current_user.id)
    return decrypt_vault_item(item)

@router.get("/{item_id}", response_model=VaultItemResponse)
def get_item(item_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
     
     item = get_vault_item(db, item_id, get_current_user.id)

     if not item: 
          raise HTTPException(
               status_code = status.HTTP_404_NOT_FOUND, 
               detail="Item not found"
          )
     return decrypt_vault_item(item)


@router.put("/{item_id}", response_model=VaultItemResponse)
def update_item(item_id: str, item_in: VaultItemUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
     item = get_vault_item(db, item_id, current_user.id)

     if not item: 
          raise HTTPException(
               status_code = status.HTTP_404_NOT_FOUND,
               detail = "Item not found"
          )
     
     updated = update_vault_item(db, item, item_in)
     return decrypt_vault_item(updated)


@router.delete("/{item_id}", status_code = status.HTTP_204_NO_CONTENT )
def delete_item(item_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
     item = get_vault_item(db, item_id, current_user.id)

     if not item: 
          raise HTTPException(
               status_code = status.HTTP_404_NOT_FOUND,
               detail = "Item not found"
          )
     
     delete_vault_item(db, item)




