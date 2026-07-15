from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import (
    UserSignupRequest,
    UserLoginRequest,
    UserProfileResponse,
    TokenResponse,
    MessageResponse,
)
from app.services.user_service import get_user_by_email, create_user, authenticate_user
from app.core.security import create_access_token, get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


# ── POST /signup ─────────────────────────────────────────────────────────────

@router.post(
    "/signup",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user account",
)
def signup(payload: UserSignupRequest, db: Session = Depends(get_db)):
    """
    Create a new user account.

    - Validates that the email is not already registered.
    - Hashes the password before storing.
    - Returns a success message.
    """
    existing = get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists",
        )

    create_user(db, payload)
    return MessageResponse(message="Account created successfully")


# ── POST /login ──────────────────────────────────────────────────────────────

@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Login and receive a JWT token",
)
def login(payload: UserLoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate a user with email and password.

    - Returns a JWT access token on success.
    - Returns 401 if credentials are invalid.
    """
    user = authenticate_user(db, payload.email, payload.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is deactivated",
        )

    access_token = create_access_token(data={"sub": user.id})
    return TokenResponse(
        access_token=access_token,
        user=UserProfileResponse.model_validate(user),
    )


# ── GET /me ──────────────────────────────────────────────────────────────────

@router.get(
    "/me",
    response_model=UserProfileResponse,
    summary="Get the current user's profile",
)
def get_profile(current_user: User = Depends(get_current_user)):
    """
    Returns the authenticated user's profile information.

    Requires a valid JWT Bearer token in the Authorization header.
    """
    return UserProfileResponse.model_validate(current_user)
