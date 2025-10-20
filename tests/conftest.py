import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
import os
import tempfile

from app.main import app
from app.database.db import get_db, Base
from app.database.models import VentaCarro, AuditoriaCarro
from app.auth.models import User
from app.auth.jwt_handler import JWTHandler

# Base de datos de prueba en memoria
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="session")
def db_session():
    """Crear sesión de base de datos para pruebas"""
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    yield session
    session.close()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(db_session):
    """Cliente de prueba para FastAPI"""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

@pytest.fixture
def sample_carro_data():
    """Datos de muestra para un carro"""
    return {
        "marca_auto": "Toyota",
        "numero_serie": 12345,
        "año_modelo": "2023-01-01",
        "disponible": True
    }

@pytest.fixture
def sample_user_data():
    """Datos de muestra para un usuario"""
    return {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword123",
        "is_active": True,
        "is_admin": False
    }

@pytest.fixture
def admin_user_data():
    """Datos de muestra para un usuario administrador"""
    return {
        "username": "admin",
        "email": "admin@example.com",
        "password": "adminpassword123",
        "is_active": True,
        "is_admin": True
    }

@pytest.fixture
def test_user(db_session, sample_user_data):
    """Crear usuario de prueba"""
    hashed_password = JWTHandler.get_password_hash(sample_user_data["password"])
    user = User(
        username=sample_user_data["username"],
        email=sample_user_data["email"],
        hashed_password=hashed_password,
        is_active=sample_user_data["is_active"],
        is_admin=sample_user_data["is_admin"]
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user

@pytest.fixture
def test_admin_user(db_session, admin_user_data):
    """Crear usuario administrador de prueba"""
    hashed_password = JWTHandler.get_password_hash(admin_user_data["password"])
    user = User(
        username=admin_user_data["username"],
        email=admin_user_data["email"],
        hashed_password=hashed_password,
        is_active=admin_user_data["is_active"],
        is_admin=admin_user_data["is_admin"]
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user

@pytest.fixture
def auth_headers(test_user):
    """Headers de autenticación para usuario de prueba"""
    token = JWTHandler.create_access_token(
        data={"sub": test_user.username, "user_id": test_user.id, "is_admin": test_user.is_admin}
    )
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def admin_auth_headers(test_admin_user):
    """Headers de autenticación para usuario administrador"""
    token = JWTHandler.create_access_token(
        data={"sub": test_admin_user.username, "user_id": test_admin_user.id, "is_admin": test_admin_user.is_admin}
    )
    return {"Authorization": f"Bearer {token}"}
