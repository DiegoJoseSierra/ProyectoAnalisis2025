# 🚀 Instrucciones Rápidas - Sistema de Gestión de Venta de Carros

## ⚡ Inicio Rápido

### 1. **Levantar el Backend (API)**
```bash
# Navegar a la carpeta Docker
cd Docker

# Levantar todos los servicios (PostgreSQL + Redis + API)
docker-compose up --build

# En otra terminal, ejecutar migraciones
cd "../Base de Datos"
alembic upgrade head
```

### 2. **Levantar el Frontend**
```bash
# Navegar a la carpeta frontend
cd frontend

# Levantar servidor local
python -m http.server 8001

# O simplemente abrir index.html en el navegador
```

### 3. **Acceder a la Aplicación**
- **Frontend Web**: http://localhost:8001
- **API Docs**: http://localhost:8000/docs
- **API Base**: http://localhost:8000

## 🔑 Credenciales por Defecto

**Nota**: Primero necesitas crear un usuario administrador desde la API o directamente en la base de datos.

### Crear Usuario Admin (desde API):
```bash
curl -X POST "http://localhost:8000/api/v1/auth/users/" \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer TU_TOKEN_AQUI" \
     -d '{
       "username": "admin",
       "email": "admin@example.com",
       "password": "admin123",
       "is_admin": true
     }'
```

## 📱 Uso del Frontend

### **1. Iniciar Sesión**
- Usa las credenciales del usuario administrador
- El sistema recordará tu sesión

### **2. Dashboard**
- Ve estadísticas en tiempo real
- Accede a acciones rápidas
- Visualiza carros recientes

### **3. Gestión de Carros**
- **Agregar**: Click en "Nuevo Carro"
- **Filtrar**: Usa los filtros en la parte superior
- **Editar**: Click en el ícono de editar
- **Eliminar**: Click en el ícono de eliminar

### **4. Auditoría**
- Ve el historial completo de cambios
- Filtra por tipo de acción, fecha, usuario
- Rastrea todas las modificaciones

### **5. Usuarios** (Solo Admin)
- Gestiona usuarios del sistema
- Asigna roles y permisos

## 🛠️ Comandos Útiles

### **Backend**
```bash
# Ver logs de la API
docker-compose logs -f api

# Reiniciar solo la API
docker-compose restart api

# Ver estado de los servicios
docker-compose ps

# Parar todos los servicios
docker-compose down
```

### **Base de Datos**
```bash
# Crear nueva migración
alembic revision --autogenerate -m "descripcion"

# Aplicar migraciones
alembic upgrade head

# Revertir migración
alembic downgrade -1
```

### **Tests**
```bash
# Ejecutar todos los tests
pytest

# Ejecutar tests específicos
pytest tests/test_carros.py

# Ejecutar con cobertura
pytest --cov=app
```

## 🔧 Configuración

### **Variables de Entorno**
Crear archivo `.env` en la raíz:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/venta_carros
REDIS_HOST=localhost
REDIS_PORT=6379
SECRET_KEY=tu-clave-secreta-aqui
```

### **Frontend**
Editar `frontend/config.js`:
```javascript
const CONFIG = {
    API_BASE_URL: 'http://localhost:8000/api/v1',
    // ... más configuración
};
```

## 🐛 Solución de Problemas

### **Error de Conexión**
1. Verifica que Docker esté ejecutándose
2. Confirma que los puertos 8000 y 5432 estén libres
3. Revisa los logs: `docker-compose logs`

### **Error de CORS**
1. Verifica que la API tenga CORS configurado
2. Confirma la URL en `frontend/config.js`

### **Error de Base de Datos**
1. Ejecuta las migraciones: `alembic upgrade head`
2. Verifica la conexión a PostgreSQL
3. Revisa las variables de entorno

### **Error de Autenticación**
1. Verifica que el token JWT sea válido
2. Revisa la configuración de JWT en la API
3. Limpia el localStorage del navegador

## 📊 Estructura de Archivos

```
proyecto-api/
├── Docker/              # Configuración Docker
├── Base de Datos/       # Migraciones Alembic
├── app/                 # Código de la API
├── frontend/            # Interfaz web
├── tests/               # Tests unitarios
└── requirements.txt     # Dependencias Python
```

## 🎯 Funcionalidades Principales

### **Backend (API)**
- ✅ CRUD completo de carros
- ✅ Autenticación JWT
- ✅ Soft Delete
- ✅ Auditoría completa
- ✅ Cache con Redis
- ✅ Filtros y búsqueda
- ✅ Paginación
- ✅ Tests unitarios

### **Frontend (Web)**
- ✅ Dashboard interactivo
- ✅ Gestión visual de carros
- ✅ Sistema de autenticación
- ✅ Filtros avanzados
- ✅ Paginación
- ✅ Responsive design
- ✅ Notificaciones toast

## 🚀 Próximos Pasos

1. **Personalizar**: Modifica colores y estilos en `frontend/styles.css`
2. **Extender**: Agrega nuevas funcionalidades en `app/`
3. **Desplegar**: Configura para producción
4. **Monitorear**: Implementa logging y métricas

## 📞 Soporte

- **Documentación API**: http://localhost:8000/docs
- **Documentación Frontend**: `frontend/README.md`
- **Logs**: `docker-compose logs`

---

**¡Disfruta usando tu Sistema de Gestión de Venta de Carros!** 🚗✨
