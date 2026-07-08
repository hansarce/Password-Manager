from sqlalchemy.orm import Session
from app.models.vault import VaultItem
from app.schemas.vault import VaultItemCreate, VaultItemUpdate
from app.core.security import encrypt_data, decrypt_data

def get_vault_items(db: Session, user_id:  str )-> list[VaultItem]:
    return db.query(VaultItem).filter(
        VaultItem.user_id == user_id
    ).order_by(VaultItem.created_at.desc()).all()

def get_vault_item(db: Session, user_id: str, item_id: str) -> VaultItem | None:
    return db.query(VaultItem).filter(
        VaultItem.id == item_id,
        VaultItem.user_id == user_id
    ).first()

def create_vault_item(db:Session, item_in: VaultItemCreate, user_id: str) -> VaultItem:
    item = VaultItem(
        service_name=item_in.service_name,
        website_url=item_in.website_url,
        username=item_in.username,
        encrypted_password=encrypt_data(item_in.password),  # encrypt here
        category=item_in.category,
        icon_url=item_in.icon_url,
        notes=item_in.notes,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item 

def update_vault_item(db:Session, item: VaultItem, item_in: VaultItemUpdate) -> VaultItem:
    if item_in.service_name is not None:
        item.service_name = item_in.service_name
    if item_in.website_url is not None:
        item.website_url = item_in.website_url
    if item_in.username is not None:
        item.username = item_in.username
    if item_in.password is not None:
        item.encrypted_password = encrypt_data(item_in.password)
    if item_in.category is not None:
        item.category = item_in.category
    if item_in.icon_url is not None:
        item.icon_url = item_in.icon_url
    if item_in.notes is not None:
        item.notes = item_in.notes

    db.commit()
    db.refresh(item_in)
    return item

def delete_vault_item(db: Session, item:VaultItem) -> VaultItem: 
    db.delete(item)
    db.commit()
    

def decrypt_vault_item(item: VaultItem) -> dict: 
    return {
        "id": item.id,
        "service_name": item.service_name,
        "website_url": item.website_url,
        "username": item.username,
        "password": decrypt_data(item.encrypted_password),
        "category": item.category.value,
        "icon_url": item.icon_url,
        "notes": item.notes,
        "created_at": item.created_at,
        "updated_at": item.updated_at,
    }
    



