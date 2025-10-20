import pytest
from datetime import date

class TestCarrosAPI:
    """Tests para la API de carros"""
    
    def test_crear_carro_exitoso(self, client, sample_carro_data):
        """Test crear carro exitosamente"""
        response = client.post("/api/v1/carros/", json=sample_carro_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["marca_auto"] == sample_carro_data["marca_auto"]
        assert data["numero_serie"] == sample_carro_data["numero_serie"]
        assert data["disponible"] == sample_carro_data["disponible"]
        assert "id" in data
        assert "fecha_creacion" in data

    def test_crear_carro_numero_serie_duplicado(self, client, sample_carro_data):
        """Test crear carro con número de serie duplicado"""
        # Crear primer carro
        client.post("/api/v1/carros/", json=sample_carro_data)
        
        # Intentar crear segundo carro con mismo número de serie
        response = client.post("/api/v1/carros/", json=sample_carro_data)
        assert response.status_code == 400
        assert "Ya existe un carro con el número de serie" in response.json()["detail"]

    def test_crear_carro_datos_invalidos(self, client):
        """Test crear carro con datos inválidos"""
        invalid_data = {
            "marca_auto": "",  # Marca vacía
            "numero_serie": -1,  # Número negativo
            "año_modelo": "1800-01-01",  # Año muy antiguo
            "disponible": True
        }
        
        response = client.post("/api/v1/carros/", json=invalid_data)
        assert response.status_code == 422  # Validation error

    def test_obtener_carro_por_id(self, client, sample_carro_data):
        """Test obtener carro por ID"""
        # Crear carro
        create_response = client.post("/api/v1/carros/", json=sample_carro_data)
        carro_id = create_response.json()["id"]
        
        # Obtener carro
        response = client.get(f"/api/v1/carros/{carro_id}")
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == carro_id
        assert data["marca_auto"] == sample_carro_data["marca_auto"]

    def test_obtener_carro_no_existe(self, client):
        """Test obtener carro que no existe"""
        response = client.get("/api/v1/carros/99999")
        assert response.status_code == 404

    def test_obtener_todos_los_carros(self, client, sample_carro_data):
        """Test obtener todos los carros"""
        # Crear algunos carros
        for i in range(3):
            carro_data = sample_carro_data.copy()
            carro_data["numero_serie"] = sample_carro_data["numero_serie"] + i
            client.post("/api/v1/carros/", json=carro_data)
        
        # Obtener todos los carros
        response = client.get("/api/v1/carros/")
        assert response.status_code == 200
        
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert "page" in data
        assert "size" in data
        assert "pages" in data
        assert "has_next" in data
        assert "has_prev" in data
        assert len(data["items"]) >= 3

    def test_filtrar_carros_por_marca(self, client, sample_carro_data):
        """Test filtrar carros por marca"""
        # Crear carros con diferentes marcas
        marcas = ["Toyota", "Honda", "Ford"]
        for i, marca in enumerate(marcas):
            carro_data = sample_carro_data.copy()
            carro_data["marca_auto"] = marca
            carro_data["numero_serie"] = sample_carro_data["numero_serie"] + i
            client.post("/api/v1/carros/", json=carro_data)
        
        # Filtrar por marca Toyota
        response = client.get("/api/v1/carros/?marca=Toyota")
        assert response.status_code == 200
        
        data = response.json()
        assert all(carro["marca_auto"] == "Toyota" for carro in data["items"])

    def test_filtrar_carros_por_disponibilidad(self, client, sample_carro_data):
        """Test filtrar carros por disponibilidad"""
        # Crear carros disponibles y no disponibles
        carro_data = sample_carro_data.copy()
        carro_data["disponible"] = True
        carro_data["numero_serie"] = 1001
        client.post("/api/v1/carros/", json=carro_data)
        
        carro_data["disponible"] = False
        carro_data["numero_serie"] = 1002
        client.post("/api/v1/carros/", json=carro_data)
        
        # Filtrar por disponibles
        response = client.get("/api/v1/carros/?disponible=true")
        assert response.status_code == 200
        
        data = response.json()
        assert all(carro["disponible"] == True for carro in data["items"])

    def test_actualizar_carro(self, client, sample_carro_data):
        """Test actualizar carro"""
        # Crear carro
        create_response = client.post("/api/v1/carros/", json=sample_carro_data)
        carro_id = create_response.json()["id"]
        
        # Actualizar carro
        update_data = {"marca_auto": "Honda", "disponible": False}
        response = client.put(f"/api/v1/carros/{carro_id}", json=update_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["marca_auto"] == "Honda"
        assert data["disponible"] == False

    def test_eliminar_carro(self, client, sample_carro_data):
        """Test eliminar carro (Soft Delete)"""
        # Crear carro
        create_response = client.post("/api/v1/carros/", json=sample_carro_data)
        carro_id = create_response.json()["id"]
        
        # Eliminar carro
        response = client.delete(f"/api/v1/carros/{carro_id}")
        assert response.status_code == 204
        
        # Verificar que el carro no se puede obtener
        response = client.get(f"/api/v1/carros/{carro_id}")
        assert response.status_code == 404

    def test_paginacion(self, client, sample_carro_data):
        """Test paginación de carros"""
        # Crear varios carros
        for i in range(15):
            carro_data = sample_carro_data.copy()
            carro_data["numero_serie"] = sample_carro_data["numero_serie"] + i
            client.post("/api/v1/carros/", json=carro_data)
        
        # Obtener primera página
        response = client.get("/api/v1/carros/?limit=10&skip=0")
        assert response.status_code == 200
        
        data = response.json()
        assert data["page"] == 1
        assert data["size"] <= 10
        assert data["has_next"] == True
        assert data["has_prev"] == False
        
        # Obtener segunda página
        response = client.get("/api/v1/carros/?limit=10&skip=10")
        assert response.status_code == 200
        
        data = response.json()
        assert data["page"] == 2
        assert data["has_next"] == False
        assert data["has_prev"] == True

    def test_obtener_carros_disponibles(self, client, sample_carro_data):
        """Test obtener solo carros disponibles"""
        # Crear carros disponibles y no disponibles
        carro_data = sample_carro_data.copy()
        carro_data["disponible"] = True
        carro_data["numero_serie"] = 2001
        client.post("/api/v1/carros/", json=carro_data)
        
        carro_data["disponible"] = False
        carro_data["numero_serie"] = 2002
        client.post("/api/v1/carros/", json=carro_data)
        
        # Obtener solo disponibles
        response = client.get("/api/v1/carros/disponibles/")
        assert response.status_code == 200
        
        data = response.json()
        assert all(carro["disponible"] == True for carro in data)

    def test_marcar_carro_no_disponible(self, client, sample_carro_data):
        """Test marcar carro como no disponible"""
        # Crear carro
        create_response = client.post("/api/v1/carros/", json=sample_carro_data)
        carro_id = create_response.json()["id"]
        
        # Marcar como no disponible
        response = client.patch(f"/api/v1/carros/{carro_id}/marcar-no-disponible")
        assert response.status_code == 200
        
        data = response.json()
        assert data["disponible"] == False

    def test_buscar_por_numero_serie(self, client, sample_carro_data):
        """Test buscar carro por número de serie"""
        # Crear carro
        create_response = client.post("/api/v1/carros/", json=sample_carro_data)
        numero_serie = create_response.json()["numero_serie"]
        
        # Buscar por número de serie
        response = client.get(f"/api/v1/carros/numero-serie/{numero_serie}")
        assert response.status_code == 200
        
        data = response.json()
        assert data["numero_serie"] == numero_serie
