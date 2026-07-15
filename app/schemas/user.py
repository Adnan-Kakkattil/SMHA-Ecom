from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


# ── Request Schemas ──────────────────────────────────────────────────────────

class UserSignupRequest(BaseModel):
    """Schema for user registration."""

    first_name: str = Field(..., min_length=1, max_length=100, examples=["John"])
    last_name: str = Field(..., min_length=1, max_length=100, examples=["Doe"])
    email: EmailStr = Field(..., examples=["john.doe@example.com"])
    phone: str | None = Field(None, max_length=20, examples=["+919876543210"])
    password: str = Field(..., min_length=8, max_length=128, examples=["StrongP@ss1"])


class UserLoginRequest(BaseModel):
    """Schema for user login."""

    email: EmailStr = Field(..., examples=["john.doe@example.com"])
    password: str = Field(..., examples=["StrongP@ss1"])


# ── Response Schemas ─────────────────────────────────────────────────────────

class UserProfileResponse(BaseModel):
    """Schema for user profile data returned by the API."""

    id: str
    first_name: str
    last_name: str
    email: str
    phone: str | None
    is_active: bool
    is_verified: bool
    role: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    """Schema for JWT token returned after login."""

    access_token: str
    token_type: str = "bearer"
    user: UserProfileResponse


class MessageResponse(BaseModel):
    """Generic message response."""

    message: str
