from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from ..database.db import Base

class User(Base):
    """
    Modelo de usuario para autenticación
    
    Campos:
    - id: Identificador único
    - username: Nombre de usuario único
    - email: Email único
    - hashed_password: Contraseña hasheada
    - is_active: Si el usuario está activo
    - is_admin: Si el usuario es administrador
    - created_at: Fecha de creación
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
