import pytest
from app.auth.jwt_handler import JWTHandler

class TestAuthAPI:
    """Tests para la API de autenticación"""
    
    def test_login_exitoso(self, client, test_user, sample_user_data):
        """Test login exitoso"""
        login_data = {
            "username": sample_user_data["username"],
            "password": sample_user_data["password"]
        }
        
        response = client.post("/api/v1/auth/login", json=login_data)
        assert response.status_code == 200
        
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert "expires_in" in data

    def test_login_credenciales_incorrectas(self, client, sample_user_data):
        """Test login con credenciales incorrectas"""
        login_data = {
            "username": sample_user_data["username"],
            "password": "password_incorrecta"
        }
        
        response = client.post("/api/v1/auth/login", json=login_data)
        assert response.status_code == 401

    def test_login_usuario_inexistente(self, client):
        """Test login con usuario que no existe"""
        login_data = {
            "username": "usuario_inexistente",
            "password": "cualquier_password"
        }
        
        response = client.post("/api/v1/auth/login", json=login_data)
        assert response.status_code == 401

    def test_crear_usuario_exitoso(self, client, admin_auth_headers):
        """Test crear usuario exitosamente (requiere admin)"""
        user_data = {
            "username": "nuevo_usuario",
            "email": "nuevo@example.com",
            "password": "password123",
            "is_active": True,
            "is_admin": False
        }
        
        response = client.post(
            "/api/v1/auth/users/", 
            json=user_data,
            headers=admin_auth_headers
        )
        assert response.status_code == 201
        
        data = response.json()
        assert data["username"] == user_data["username"]
        assert data["email"] == user_data["email"]
        assert "id" in data
        assert "created_at" in data

    def test_crear_usuario_sin_permisos_admin(self, client, auth_headers):
        """Test crear usuario sin permisos de administrador"""
        user_data = {
            "username": "nuevo_usuario",
            "email": "nuevo@example.com",
            "password": "password123"
        }
        
        response = client.post(
            "/api/v1/auth/users/", 
            json=user_data,
            headers=auth_headers
        )
        assert response.status_code == 403

    def test_acceso_endpoint_protegido(self, client, auth_headers):
        """Test acceso a endpoint protegido con token válido"""
        response = client.get("/api/v1/auth/me", headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "id" in data
        assert "username" in data
        assert "email" in data

    def test_acceso_endpoint_sin_token(self, client):
        """Test acceso a endpoint protegido sin token"""
        response = client.get("/api/v1/auth/me")
        assert response.status_code == 401

    def test_acceso_endpoint_token_invalido(self, client):
        """Test acceso a endpoint protegido con token inválido"""
        headers = {"Authorization": "Bearer token_invalido"}
        response = client.get("/api/v1/auth/me", headers=headers)
        assert response.status_code == 401

    def test_obtener_perfil_usuario(self, client, auth_headers, test_user):
        """Test obtener perfil del usuario actual"""
        response = client.get("/api/v1/auth/me", headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == test_user.id
        assert data["username"] == test_user.username
        assert data["email"] == test_user.email

    def test_actualizar_perfil_usuario(self, client, auth_headers):
        """Test actualizar perfil del usuario actual"""
        update_data = {
            "email": "nuevo_email@example.com"
        }
        
        response = client.put(
            "/api/v1/auth/me", 
            json=update_data,
            headers=auth_headers
        )
        assert response.status_code == 200
        
        data = response.json()
        assert data["email"] == update_data["email"]

    def test_listar_usuarios_admin(self, client, admin_auth_headers):
        """Test listar usuarios (requiere admin)"""
        response = client.get("/api/v1/auth/users/", headers=admin_auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert isinstance(data["items"], list)

    def test_listar_usuarios_sin_permisos_admin(self, client, auth_headers):
        """Test listar usuarios sin permisos de administrador"""
        response = client.get("/api/v1/auth/users/", headers=auth_headers)
        assert response.status_code == 403

class TestJWT:
    """Tests para funcionalidad JWT"""
    
    def test_crear_token(self):
        """Test crear token JWT"""
        data = {"sub": "testuser", "user_id": 1}
        token = JWTHandler.create_access_token(data)
        
        assert isinstance(token, str)
        assert len(token) > 0

    def test_verificar_token_valido(self):
        """Test verificar token JWT válido"""
        data = {"sub": "testuser", "user_id": 1}
        token = JWTHandler.create_access_token(data)
        
        payload = JWTHandler.verify_token(token)
        assert payload is not None
        assert payload["sub"] == "testuser"
        assert payload["user_id"] == 1

    def test_verificar_token_invalido(self):
        """Test verificar token JWT inválido"""
        token_invalido = "token.invalido.aqui"
        payload = JWTHandler.verify_token(token_invalido)
        
        assert payload is None

    def test_hash_password(self):
        """Test hashing de contraseña"""
        password = "testpassword123"
        hashed = JWTHandler.get_password_hash(password)
        
        assert isinstance(hashed, str)
        assert hashed != password
        assert len(hashed) > 0

    def test_verify_password_correcta(self):
        """Test verificar contraseña correcta"""
        password = "testpassword123"
        hashed = JWTHandler.get_password_hash(password)
        
        assert JWTHandler.verify_password(password, hashed) == True

    def test_verify_password_incorrecta(self):
        """Test verificar contraseña incorrecta"""
        password = "testpassword123"
        password_incorrecta = "password_incorrecta"
        hashed = JWTHandler.get_password_hash(password)
        
        assert JWTHandler.verify_password(password_incorrecta, hashed) == False
