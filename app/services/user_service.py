from sqlalchemy.orm import Session

from app.models.user import User
from app.core.security import hash_password, verify_password
from app.schemas.user import UserSignupRequest


def get_user_by_email(db: Session, email: str) -> User | None:
    """Fetch a user by their email address."""
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, user_data: UserSignupRequest) -> User:
    """Create a new user account with a hashed password."""
    user = User(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        email=user_data.email,
        phone=user_data.phone,
        hashed_password=hash_password(user_data.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Verify credentials and return the user if valid, else None."""
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user
