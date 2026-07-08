from sqlalchemy.orm import Session
from app.models.security_code import SecurityCode, RecoveryCode
from app.schemas.security_code import SecurityCodeCreate, SecurityCodeUpdate
from app.core.security import encrypt_data, decrypt_data


def get_security_codes(db: Session, user_id: str) -> list[SecurityCode]:
    return db.query(SecurityCode).filter(
        SecurityCode.user_id == user_id
    ).order_by(SecurityCode.created_at.desc()).all()


def get_security_code(
    db: Session, code_id: str, user_id: str
) -> SecurityCode | None:
    return db.query(SecurityCode).filter(
        SecurityCode.id == code_id,
        SecurityCode.user_id == user_id
    ).first()


def create_security_code(
    db: Session, code_in: SecurityCodeCreate, user_id: str
) -> SecurityCode:
    # Create the parent entry
    sc = SecurityCode(
        user_id=user_id,
        service_name=code_in.service_name,
        email=code_in.email,
        category=code_in.category,
        icon_url=code_in.icon_url,
    )
    db.add(sc)
    db.flush()  # flush to get sc.id without fully committing

    # Create each recovery code linked to the parent
    for rc in code_in.recovery_codes:
        recovery = RecoveryCode(
            security_code_id=sc.id,
            code_index=rc.code_index,
            encrypted_code=encrypt_data(rc.code),
        )
        db.add(recovery)

    db.commit()
    db.refresh(sc)
    return sc


def delete_security_code(db: Session, sc: SecurityCode) -> None:
    db.delete(sc)
    db.commit()


def decrypt_security_code(sc: SecurityCode, db: Session) -> dict:
    """Returns security code with all recovery codes decrypted"""
    codes = db.query(RecoveryCode).filter(
        RecoveryCode.security_code_id == sc.id
    ).order_by(RecoveryCode.code_index).all()

    return {
        "id": sc.id,
        "service_name": sc.service_name,
        "email": sc.email,
        "category": sc.category.value,
        "icon_url": sc.icon_url,
        "created_at": sc.created_at,
        "updated_at": sc.updated_at,
        "recovery_codes": [
            {
                "id": rc.id,
                "code_index": rc.code_index,
                "code": decrypt_data(rc.encrypted_code),
            }
            for rc in codes
        ],
    }