from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    """Esquema base para usuario"""
    username: str
    email: EmailStr
    is_active: bool = True
    is_admin: bool = False

class UserCreate(UserBase):
    """Esquema para crear usuario"""
    password: str

    @validator('password')
    def validate_password(cls, v):
        if len(v) < 6:
            raise ValueError('La contraseña debe tener al menos 6 caracteres')
        return v

    @validator('username')
    def validate_username(cls, v):
        if len(v) < 3:
            raise ValueError('El nombre de usuario debe tener al menos 3 caracteres')
        return v.lower()

class UserUpdate(BaseModel):
    """Esquema para actualizar usuario"""
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None
    is_admin: Optional[bool] = None

    @validator('username')
    def validate_username(cls, v):
        if v is not None and len(v) < 3:
            raise ValueError('El nombre de usuario debe tener al menos 3 caracteres')
        return v.lower() if v else v

class UserResponse(UserBase):
    """Esquema para respuesta de usuario"""
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    """Esquema para login de usuario"""
    username: str
    password: str

class Token(BaseModel):
    """Esquema para token JWT"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int

class TokenData(BaseModel):
    """Esquema para datos del token"""
    username: Optional[str] = None
    user_id: Optional[int] = None
    is_admin: Optional[bool] = None
