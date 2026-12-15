from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hash_password

def create_user(db:Session,user_data:UserCreate)->User:
    existing_user=db.query(User).filter(
        (User.username==user_data.username)|
        (User.email==user_data.email)
    ).first()

    if existing_user:
        if existing_user.username==user_data.username:
            raise ValueError("Username already exists")

        raise ValueError("Email already exists")

    new_user=User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hash_password(user_data.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user