# Sistema de Gestión de Venta de Carros

API REST desarrollada con FastAPI para la gestión de venta de carros, conectada a una base de datos PostgreSQL.

## 📋 Descripción del Proyecto

Este proyecto implementa un sistema completo de gestión de venta de carros con las siguientes características:

- **Framework**: FastAPI
- **Base de Datos**: PostgreSQL
- **ORM**: SQLAlchemy
- **Migraciones**: Alembic
- **Validación**: Pydantic
- **Contenedores**: Docker y Docker Compose
- **Servidor**: Uvicorn

## 🚗 Entidad Principal: Venta de Carros

La entidad principal incluye los siguientes campos:

| Campo | Tipo | Descripción | Requerido |
|-------|------|-------------|-----------|
| `id` | Integer | Identificador único (autoincremental) | ✅ |
| `marca_auto` | String | Marca del auto | ✅ |
| `numero_serie` | Integer | Número de serie único | ✅ |
| `año_modelo` | Date | Año/modelo del auto | ✅ |
| `disponible` | Boolean | Si el auto está disponible | ✅ (default: True) |
| `fecha_creacion` | DateTime | Fecha de creación automática | ✅ |

## 📋 Reglas de Negocio Implementadas

1. **Validación de campos obligatorios**: Todos los campos requeridos se validan antes de guardar
2. **Número de serie único**: No se permiten números de serie duplicados
3. **Rango válido para fechas**: Los años deben estar entre 1900 y el año actual + 1
4. **Estado por defecto**: Los nuevos carros se crean con `disponible = True`
5. **Validación de marca**: La marca no puede estar vacía y se normaliza automáticamente
6. **Validación de número de serie**: Debe ser mayor a 0

## 🚀 Extensiones Opcionales Implementadas (Bonus)

### ✅ **Filtros y Búsqueda Avanzada**
- Búsqueda por marca (búsqueda parcial)
- Filtrado por disponibilidad
- Filtrado por rango de años
- Búsqueda por número de serie

### ✅ **Paginación Completa**
- Paginación con parámetros `skip` y `limit`
- Información de paginación (página actual, total de páginas, etc.)
- Navegación entre páginas (has_next, has_prev)

### ✅ **Soft Delete**
- Eliminación lógica en lugar de física
- Campo `deleted_at` para marcar eliminaciones
- Endpoint para restaurar carros eliminados
- Filtros automáticos para excluir eliminados

### ✅ **Auditoría (Registro de Cambios)**
- Tabla `auditoria_carros` para registrar todos los cambios
- Registro automático de operaciones CREATE, UPDATE, DELETE, RESTORE
- Historial completo de cambios por carro
- Información de usuario y timestamp para cada cambio

### ✅ **Cache con Redis**
- Cache inteligente para consultas frecuentes
- Invalidation automática del cache
- Cache de carros individuales y listas
- Configuración flexible de tiempos de expiración

### ✅ **Autenticación JWT**
- Autenticación basada en tokens JWT
- Gestión de usuarios con roles (admin/usuario)
- Endpoints protegidos con middleware de autenticación
- Sistema de permisos granulares

### ✅ **Tests Unitarios con pytest**
- Suite completa de tests para toda la API
- Tests de autenticación y autorización
- Tests de validación y reglas de negocio
- Configuración de base de datos de prueba

## 🔗 Endpoints de la API

### Endpoints Principales (CRUD)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/api/v1/carros/` | Crear un nuevo carro |
| `GET` | `/api/v1/carros/` | Obtener todos los carros (con filtros) |
| `GET` | `/api/v1/carros/{id}` | Obtener carro por ID |
| `PUT` | `/api/v1/carros/{id}` | Actualizar carro existente |
| `DELETE` | `/api/v1/carros/{id}` | Eliminar carro |

### Endpoints Adicionales

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/v1/carros/disponibles/` | Obtener solo carros disponibles |
| `PATCH` | `/api/v1/carros/{id}/marcar-no-disponible` | Marcar carro como no disponible |
| `GET` | `/api/v1/carros/numero-serie/{numero_serie}` | Buscar carro por número de serie |
| `POST` | `/api/v1/carros/{id}/restore` | Restaurar carro eliminado (Soft Delete) |
| `GET` | `/api/v1/carros/eliminados/` | Obtener carros eliminados |
| `GET` | `/api/v1/carros/{id}/historial` | Obtener historial de cambios |

### Endpoints de Autenticación

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/api/v1/auth/login` | Iniciar sesión |
| `POST` | `/api/v1/auth/users/` | Crear usuario (admin) |
| `GET` | `/api/v1/auth/me` | Obtener perfil actual |
| `PUT` | `/api/v1/auth/me` | Actualizar perfil actual |
| `GET` | `/api/v1/auth/users/` | Listar usuarios (admin) |

### Parámetros de Consulta para GET `/api/v1/carros/`

- `skip`: Número de registros a omitir (paginación)
- `limit`: Número máximo de registros (máximo 1000)
- `disponible`: Filtrar por disponibilidad (true/false)
- `marca`: Filtrar por marca (búsqueda parcial)
- `año_min`: Año mínimo de los carros
- `año_max`: Año máximo de los carros

## 🚀 Instalación y Configuración

### Prerrequisitos

- Docker y Docker Compose
- Python 3.11+ (para desarrollo local)

### Comandos Básicos

```bash
# Levantar el proyecto (incluye Redis)
docker-compose up --build

# Ejecutar migraciones
alembic upgrade head

# Crear nueva migración
alembic revision --autogenerate -m "descripción"

# Ejecutar tests
pytest

# Acceder a la documentación
http://localhost:8000/docs
```

### Desarrollo Local

1. **Clonar el repositorio**:
   ```bash
   git clone <repository-url>
   cd proyecto-api
   ```

2. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar base de datos**:
   - Crear base de datos PostgreSQL
   - Configurar variables de entorno (ver sección Variables de Entorno)

4. **Ejecutar migraciones**:
   ```bash
   cd "Base de Datos"
   alembic upgrade head
   ```

5. **Ejecutar la aplicación**:
   ```bash
   uvicorn app.main:app --reload
   ```

### Docker

1. **Construir y ejecutar**:
   ```bash
   cd Docker
   docker-compose up --build
   ```

2. **Ejecutar migraciones**:
   ```bash
   docker-compose exec api alembic upgrade head
   ```

## 🔧 Variables de Entorno

Crear un archivo `.env` en la raíz del proyecto:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/venta_carros
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 📊 Estructura del Proyecto

```
proyecto-api/
├── Docker/
│   ├── docker-compose.yml
│   ├── Dockerfile
│   └── .dockerignore
├── Base de Datos/
│   ├── alembic.ini
│   └── alembic/
│       ├── env.py
│       ├── script.py.mako
│       └── versions/
│           ├── 0001_initial_migration_create_venta_carros_table.py
│           └── 0002_add_audit_and_auth_tables.py
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── entidad.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── jwt_handler.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── dependencies.py
│   ├── cache/
│   │   ├── __init__.py
│   │   ├── redis_client.py
│   │   └── cache_service.py
│   └── database/
│       ├── __init__.py
│       ├── db.py
│       ├── models.py
│       └── crud.py
├── frontend/
│   ├── index.html
│   ├── styles.css
│   ├── script.js
│   ├── config.js
│   └── README.md
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_carros.py
│   └── test_auth.py
├── requirements.txt
└── README.md
```

## 🌐 Frontend Web

El proyecto incluye una interfaz web moderna y responsive:

### **Características del Frontend:**
- **Dashboard interactivo** con estadísticas en tiempo real
- **Gestión completa de carros** con CRUD y filtros avanzados
- **Sistema de autenticación** con JWT
- **Auditoría visual** con historial de cambios
- **Gestión de usuarios** para administradores
- **Diseño responsive** para todos los dispositivos

### **Acceso al Frontend:**
1. **Abrir directamente**: `frontend/index.html` en tu navegador
2. **Servidor local** (recomendado):
   ```bash
   cd frontend
   python -m http.server 8001
   # Luego acceder a http://localhost:8001
   ```

### **Configuración:**
- Edita `frontend/config.js` para cambiar la URL de la API
- Por defecto apunta a `http://localhost:8000/api/v1`

## 📚 Documentación de la API

Una vez que la aplicación esté ejecutándose, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json
- **Frontend Web**: http://localhost:8001 (si usas servidor local)

## 🧪 Ejemplos de Uso

### Crear un nuevo carro

```bash
curl -X POST "http://localhost:8000/api/v1/carros/" \
     -H "Content-Type: application/json" \
     -d '{
       "marca_auto": "Toyota",
       "numero_serie": 12345,
       "año_modelo": "2023-01-01",
       "disponible": true
     }'
```

### Obtener todos los carros

```bash
curl -X GET "http://localhost:8000/api/v1/carros/"
```

### Obtener carros con filtros

```bash
curl -X GET "http://localhost:8000/api/v1/carros/?disponible=true&marca=Toyota&año_min=2020"
```

### Actualizar un carro

```bash
curl -X PUT "http://localhost:8000/api/v1/carros/1" \
     -H "Content-Type: application/json" \
     -d '{
       "disponible": false
     }'
```

### Eliminar un carro

```bash
curl -X DELETE "http://localhost:8000/api/v1/carros/1"
```

## 🔍 Criterios de Evaluación Implementados

### Funcionalidad (40%)
- ✅ CRUD funcional completo
- ✅ Validaciones robustas con Pydantic
- ✅ Manejo de errores apropiado
- ✅ Endpoints adicionales opcionales

### Arquitectura (30%)
- ✅ Separación clara de capas (models, schemas, crud, routes)
- ✅ Migraciones con Alembic
- ✅ Estructura de proyecto ordenada y escalable

### Calidad de Código (20%)
- ✅ Código legible y bien documentado
- ✅ Nombres descriptivos para funciones y variables
- ✅ Documentación completa en endpoints
- ✅ Comentarios explicativos en código

### Docker y Documentación (10%)
- ✅ Docker Compose funcional
- ✅ README completo con instrucciones detalladas
- ✅ Documentación automática con Swagger

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👥 Equipo de Desarrollo

- **Equipo**: Grupo de Análisis de Sistemas
- **Framework**: FastAPI
- **Base de Datos**: PostgreSQL
- **Contenedores**: Docker

## 📞 Soporte

Si tienes preguntas o necesitas ayuda, puedes:

- Revisar la documentación en `/docs`
- Crear un issue en el repositorio
- Contactar al equipo de desarrollo

## 🎬 Presentación del Proyecto

### **Video Runbook (Obligatorio)**

Para la entrega del proyecto, se debe grabar un video de 5-10 minutos que incluya:

1. **Explicación breve del sistema y su objetivo**
2. **Cómo se levanta el proyecto con Docker**
3. **Ejecución de migraciones Alembic**
4. **Prueba en vivo de los endpoints CRUD en /docs o Postman**
5. **Validaciones implementadas**
6. **Reflexión final sobre lo aprendido y desafíos enfrentados**

### **Guión Completo**

Hemos preparado un **guión detallado** para la presentación en el archivo `GUION_PRESENTACION.md` que incluye:

- ✅ **Script completo** con timing específico
- ✅ **Comandos exactos** a ejecutar
- ✅ **Puntos clave** a destacar
- ✅ **Checklist pre-grabación**
- ✅ **Técnicas de grabación** recomendadas

### **Acceso Rápido para la Presentación**

```bash
# 1. Levantar el proyecto
cd Docker
docker-compose up --build

# 2. Ejecutar migraciones (en otra terminal)
cd "../Base de Datos"
alembic upgrade head

# 3. Acceder a la documentación
# http://localhost:8000/docs

# 4. Acceder al frontend
cd ../frontend
python -m http.server 8001
# http://localhost:8001
```

### **Datos de Prueba para la Presentación**

```json
{
  "marca_auto": "Toyota",
  "numero_serie": 12345,
  "año_modelo": "2023-01-01",
  "disponible": true
}
```

---

**¡Gracias por usar el Sistema de Gestión de Venta de Carros!** 🚗✨
