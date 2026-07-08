from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hash_password

def get_user_by_email(db:Session, email: str) -> User |None:
    return db.query(User).filter(User.email == email).first()

def getuserid(db:Session, id: str) -> User |None:
    return db.query(User).filter(User.id == id).first()

def create_user(db:Session, user_in: UserCreate) -> User: 
    user = User(
        email = user_in.email,
        password = hash_password(user_in.password),
        name = user_in.name,
        )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


