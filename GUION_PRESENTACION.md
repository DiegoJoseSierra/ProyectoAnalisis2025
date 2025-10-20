# 🎬 Guión para Video Runbook - Sistema de Gestión de Venta de Carros

**Duración**: 5-10 minutos  
**Formato**: Video tipo Runbook  
**Audiencia**: Evaluadores del proyecto

---

## 📋 **ESTRUCTURA DEL VIDEO**

### **1. INTRODUCCIÓN (1 minuto)**
*[Mostrar pantalla con el logo del proyecto]*

**Script:**
> "Hola, soy [Tu nombre] del grupo [Nombre del grupo]. En este video les presento nuestro **Sistema de Gestión de Venta de Carros**, desarrollado con FastAPI, PostgreSQL y un frontend web moderno.
> 
> **El objetivo del sistema** es proporcionar una solución completa para la gestión de inventario de carros, incluyendo operaciones CRUD, autenticación JWT, auditoría completa, cache con Redis, y una interfaz web responsive.
> 
> El sistema está diseñado para ser escalable, mantenible y seguir las mejores prácticas de desarrollo."

*[Mostrar captura del README principal]*

---

### **2. ARQUITECTURA Y TECNOLOGÍAS (30 segundos)**
*[Mostrar diagrama de arquitectura o lista de tecnologías]*

**Script:**
> "Nuestro sistema utiliza:
> - **Backend**: FastAPI con Python
> - **Base de datos**: PostgreSQL con SQLAlchemy ORM
> - **Migraciones**: Alembic
> - **Cache**: Redis
> - **Autenticación**: JWT
> - **Frontend**: HTML, CSS, JavaScript vanilla
> - **Contenedores**: Docker y Docker Compose
> - **Tests**: pytest"

---

### **3. LEVANTAR EL PROYECTO CON DOCKER (2 minutos)**

#### **3.1 Mostrar estructura del proyecto**
*[Abrir terminal y mostrar estructura de carpetas]*

**Script:**
> "Primero, veamos la estructura de nuestro proyecto. Tenemos la carpeta Docker con docker-compose.yml, la aplicación en la carpeta app, migraciones en Base de Datos, y el frontend."

#### **3.2 Levantar servicios con Docker Compose**
*[Ejecutar comandos en terminal]*

**Comandos a ejecutar:**
```bash
cd Docker
docker-compose up --build
```

**Script:**
> "Ahora vamos a levantar el proyecto completo. Usamos Docker Compose para orquestar tres servicios:
> - PostgreSQL como base de datos
> - Redis para cache
> - Nuestra API FastAPI
> 
> El comando `docker-compose up --build` construye las imágenes y levanta todos los servicios."

*[Mostrar que los servicios están corriendo]*

**Script:**
> "Como pueden ver, los tres servicios están ejecutándose correctamente:
> - PostgreSQL en el puerto 5432
> - Redis en el puerto 6379  
> - API FastAPI en el puerto 8000"

---

### **4. EJECUCIÓN DE MIGRACIONES ALEMBIC (1 minuto)**
*[Abrir nueva terminal y ejecutar migraciones]*

**Comandos a ejecutar:**
```bash
cd "Base de Datos"
alembic upgrade head
```

**Script:**
> "Ahora ejecutamos las migraciones de Alembic para crear las tablas en la base de datos.
> 
> Tenemos dos migraciones:
> - La primera crea la tabla de carros con todos los campos requeridos
> - La segunda agrega las tablas de auditoría y usuarios para las extensiones opcionales
> 
> El comando `alembic upgrade head` aplica todas las migraciones pendientes."

*[Mostrar que las migraciones se ejecutaron correctamente]*

---

### **5. PRUEBA EN VIVO DE ENDPOINTS CRUD (3 minutos)**

#### **5.1 Acceder a la documentación Swagger**
*[Abrir navegador en http://localhost:8000/docs]*

**Script:**
> "Ahora vamos a probar los endpoints CRUD en vivo. Primero accedemos a la documentación automática de Swagger en /docs."

#### **5.2 Probar endpoint POST (Crear carro)**
*[Usar la interfaz de Swagger para crear un carro]*

**Script:**
> "Vamos a crear un nuevo carro. Hago clic en POST /api/v1/carros/ y luego en 'Try it out'.
> 
> Ingreso los datos:
> - Marca: Toyota
> - Número de serie: 12345
> - Año/modelo: 2023-01-01
> - Disponible: true
> 
> Ejecuto la petición... ¡Perfecto! El carro se creó exitosamente con ID 1."

#### **5.3 Probar endpoint GET (Obtener carros)**
*[Probar GET /api/v1/carros/]*

**Script:**
> "Ahora probemos el endpoint GET para obtener todos los carros. Como pueden ver, retorna la lista con paginación y el carro que acabamos de crear."

#### **5.4 Probar endpoint PUT (Actualizar carro)**
*[Actualizar el carro creado]*

**Script:**
> "Probemos la actualización. Cambio la marca a Honda y ejecuto el PUT. El carro se actualiza correctamente."

#### **5.5 Probar endpoint DELETE (Eliminar carro)**
*[Eliminar el carro]*

**Script:**
> "Finalmente, probemos la eliminación. El DELETE funciona correctamente, implementando Soft Delete."

#### **5.6 Mostrar endpoints adicionales**
*[Mostrar otros endpoints como /disponibles/, /numero-serie/, etc.]*

**Script:**
> "También implementamos endpoints adicionales como obtener solo carros disponibles, buscar por número de serie, y endpoints de auditoría."

---

### **6. DEMOSTRACIÓN DEL FRONTEND (1.5 minutos)**
*[Abrir frontend en http://localhost:8001]*

**Script:**
> "Ahora les muestro nuestro frontend web moderno. Accedemos a http://localhost:8001.
> 
> **Características del frontend:**
> - Dashboard con estadísticas en tiempo real
> - Gestión visual de carros con filtros avanzados
> - Sistema de autenticación
> - Interfaz responsive para todos los dispositivos
> - Notificaciones toast para feedback del usuario"

*[Navegar por las diferentes secciones del frontend]*

**Script:**
> "Como pueden ver, el frontend se conecta perfectamente con nuestra API y proporciona una experiencia de usuario excelente."

---

### **7. VALIDACIONES IMPLEMENTADAS (1 minuto)**
*[Mostrar código de validaciones o probar en Swagger]*

**Script:**
> "Implementamos validaciones robustas tanto en el backend como en el frontend:
> 
> **Validaciones de Backend (Pydantic):**
> - Campos obligatorios validados
> - Número de serie único (no duplicados)
> - Rango válido para fechas (1900 a año actual + 1)
> - Validación de marca (no vacía, normalizada)
> - Número de serie mayor a 0
> 
> **Validaciones de Frontend:**
> - Validación en tiempo real en formularios
> - Mensajes de error claros
> - Prevención de envío con datos inválidos"

*[Mostrar ejemplo de validación fallida]*

**Script:**
> "Por ejemplo, si intento crear un carro con número de serie duplicado, el sistema valida y retorna un error claro."

---

### **8. EXTENSIONES OPCIONALES IMPLEMENTADAS (1 minuto)**
*[Mostrar características avanzadas]*

**Script:**
> "Implementamos todas las extensiones opcionales:
> 
> ✅ **Filtros y búsqueda avanzada**
> ✅ **Paginación completa** con navegación
> ✅ **Soft Delete** para preservar datos
> ✅ **Auditoría completa** con registro de cambios
> ✅ **Cache con Redis** para optimización
> ✅ **Autenticación JWT** con roles
> ✅ **Tests unitarios** con pytest"

*[Mostrar evidencia de cada extensión]*

---

### **9. REFLEXIÓN FINAL (1 minuto)**
*[Mostrar pantalla con conclusiones]*

**Script:**
> "**Reflexión final sobre lo aprendido:**
> 
> Este proyecto nos permitió aplicar conocimientos avanzados de desarrollo web:
> - Arquitectura de microservicios con Docker
> - APIs RESTful con FastAPI
> - ORM con SQLAlchemy y migraciones
> - Autenticación y autorización
> - Cache distribuido con Redis
> - Frontend moderno con JavaScript vanilla
> - Testing automatizado
> 
> **Desafíos enfrentados:**
> - Configuración inicial de Docker Compose
> - Implementación de Soft Delete con auditoría
> - Manejo de estados en el frontend
> - Sincronización entre frontend y backend
> 
> **Resultado:**
> Un sistema completo, escalable y mantenible que cumple todos los requerimientos y va más allá con extensiones opcionales."

---

### **10. CIERRE (30 segundos)**
*[Mostrar pantalla final con información del proyecto]*

**Script:**
> "En resumen, desarrollamos un **Sistema de Gestión de Venta de Carros** completo con:
> - Backend robusto con FastAPI
> - Base de datos PostgreSQL con migraciones
> - Frontend moderno y responsive
> - Todas las extensiones opcionales implementadas
> - Documentación completa y tests
> 
> El código está disponible en nuestro repositorio y la documentación completa en el README.
> 
> ¡Gracias por su atención!"

---

## 📝 **NOTAS PARA LA GRABACIÓN**

### **Preparación:**
1. **Tener el proyecto funcionando** antes de grabar
2. **Preparar datos de prueba** (carros de ejemplo)
3. **Tener abiertas las pestañas** necesarias (Swagger, Frontend)
4. **Practicar el flujo** completo antes de grabar

### **Técnicas de grabación:**
1. **Usar pantalla completa** para mejor calidad
2. **Hablar claro y pausado**
3. **Mostrar código cuando sea relevante**
4. **Hacer pausas entre secciones**
5. **Verificar que se vean bien los textos** en pantalla

### **Elementos visuales:**
1. **Mostrar el README** en pantalla
2. **Ejecutar comandos** en terminal
3. **Navegar por Swagger** interactivamente
4. **Demostrar el frontend** en acción
5. **Mostrar código** de validaciones

### **Timing sugerido:**
- **Minuto 1**: Introducción y arquitectura
- **Minuto 2-3**: Docker y migraciones
- **Minuto 4-6**: Pruebas CRUD en Swagger
- **Minuto 7**: Frontend
- **Minuto 8**: Validaciones y extensiones
- **Minuto 9**: Reflexión final
- **Minuto 10**: Cierre

---

## 🎯 **CHECKLIST PRE-GRABACIÓN**

- [ ] Proyecto funcionando con Docker
- [ ] Migraciones ejecutadas
- [ ] Datos de prueba preparados
- [ ] Swagger accesible en /docs
- [ ] Frontend funcionando
- [ ] Terminal configurado
- [ ] Software de grabación listo
- [ ] Audio funcionando
- [ ] Guión repasado
- [ ] Práctica realizada

---

**¡Éxito en tu presentación!** 🚀✨
