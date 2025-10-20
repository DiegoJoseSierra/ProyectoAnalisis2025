from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.entidad import router as venta_carros_router
from app.database.db import engine
from app.database.models import Base

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Crear la aplicación FastAPI
app = FastAPI(
    title="Sistema de Gestión de Venta de Carros",
    description="""
    API REST para la gestión de venta de carros desarrollada con FastAPI.
    
    ## Características principales:
    
    * **CRUD completo** para la gestión de carros
    * **Validaciones robustas** con Pydantic
    * **Base de datos PostgreSQL** con SQLAlchemy
    * **Migraciones automáticas** con Alembic
    * **Dockerización** completa
    * **Documentación automática** con Swagger
    
    ## Entidad Principal: Venta de Carros
    
    La entidad principal incluye los siguientes campos:
    
    * **id**: Identificador único (autoincremental)
    * **marca_auto**: Marca del auto (texto obligatorio)
    * **numero_serie**: Número de serie (número obligatorio y único)
    * **año_modelo**: Año/modelo del auto (fecha obligatorio)
    * **disponible**: Si el auto está disponible (booleano, por defecto True)
    * **fecha_creacion**: Fecha de creación automática
    
    ## Reglas de Negocio Implementadas:
    
    1. **Validación de campos obligatorios** antes de guardar
    2. **Número de serie único** - no se permiten duplicados
    3. **Rango válido para fechas** - años entre 1900 y año actual + 1
    4. **Estado por defecto** - disponible = True para nuevos carros
    5. **Validación de marca** - no puede estar vacía y se normaliza
    6. **Validación de número de serie** - debe ser mayor a 0
    """,
    version="1.0.0",
    contact={
        "name": "Equipo de Desarrollo",
        "email": "dev@ventacarros.com",
    },
    license_info={
        "name": "MIT",
    },
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios exactos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir las rutas
app.include_router(
    venta_carros_router,
    prefix="/api/v1/carros",
    tags=["Venta de Carros"]
)

@app.get("/", tags=["Inicio"])
def read_root():
    """
    Endpoint de bienvenida
    
    Retorna información básica sobre la API
    """
    return {
        "message": "Bienvenido al Sistema de Gestión de Venta de Carros",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health", tags=["Salud"])
def health_check():
    """
    Endpoint de verificación de salud
    
    Verifica que la API esté funcionando correctamente
    """
    return {
        "status": "healthy",
        "message": "API funcionando correctamente"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
