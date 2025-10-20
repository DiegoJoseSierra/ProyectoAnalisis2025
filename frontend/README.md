# Frontend - Sistema de Gestión de Venta de Carros

Interfaz web moderna y responsive para el Sistema de Gestión de Venta de Carros.

## 🚀 Características

### ✅ **Interfaz Moderna**
- Diseño responsive que se adapta a todos los dispositivos
- Interfaz intuitiva y fácil de usar
- Tema moderno con colores profesionales
- Iconos Font Awesome para mejor UX

### ✅ **Autenticación Completa**
- Login con JWT tokens
- Gestión de sesiones persistentes
- Diferentes roles de usuario (Admin/Usuario)
- Protección de rutas según permisos

### ✅ **Dashboard Interactivo**
- Estadísticas en tiempo real
- Tarjetas con métricas importantes
- Lista de carros recientes
- Acciones rápidas

### ✅ **Gestión Completa de Carros**
- **CRUD completo**: Crear, leer, actualizar y eliminar carros
- **Filtros avanzados**: Por marca, número de serie, disponibilidad, rango de años
- **Búsqueda en tiempo real**: Filtros que se aplican automáticamente
- **Paginación inteligente**: Navegación fácil entre páginas
- **Soft Delete**: Eliminación lógica con posibilidad de restaurar

### ✅ **Sistema de Auditoría**
- Historial completo de cambios
- Filtros por tipo de acción, fecha, usuario
- Visualización clara de modificaciones
- Trazabilidad completa

### ✅ **Gestión de Usuarios** (Solo Administradores)
- Crear y editar usuarios
- Asignar roles (Admin/Usuario)
- Gestión de permisos

## 📁 Estructura del Proyecto

```
frontend/
├── index.html          # Página principal
├── styles.css          # Estilos CSS
├── script.js           # Lógica JavaScript
├── config.js           # Configuración
└── README.md           # Documentación
```

## 🛠️ Tecnologías Utilizadas

- **HTML5**: Estructura semántica
- **CSS3**: Estilos modernos con Flexbox y Grid
- **JavaScript ES6+**: Lógica de la aplicación
- **Font Awesome**: Iconos
- **Google Fonts**: Tipografía Inter

## 🚀 Instalación y Uso

### 1. **Configuración Inicial**

1. Asegúrate de que tu API esté ejecutándose en `http://localhost:8000`
2. Abre el archivo `index.html` en tu navegador
3. O sirve los archivos con un servidor web local

### 2. **Servidor Local (Recomendado)**

```bash
# Con Python
python -m http.server 8001

# Con Node.js
npx http-server -p 8001

# Con PHP
php -S localhost:8001
```

Luego accede a `http://localhost:8001`

### 3. **Configuración de la API**

Si tu API está en una URL diferente, edita el archivo `config.js`:

```javascript
const CONFIG = {
    API_BASE_URL: 'http://tu-api-url:puerto/api/v1',
    // ... resto de configuración
};
```

## 📱 Funcionalidades por Sección

### 🏠 **Dashboard**
- **Estadísticas en tiempo real**:
  - Total de carros registrados
  - Carros disponibles vs vendidos
  - Número de marcas diferentes
- **Carros recientes**: Últimos 5 carros agregados
- **Acciones rápidas**: Botones para tareas comunes

### 🚗 **Gestión de Carros**
- **Lista completa** con información detallada
- **Filtros avanzados**:
  - Búsqueda por marca (búsqueda parcial)
  - Filtro por número de serie
  - Filtro por disponibilidad
  - Rango de años (mínimo y máximo)
- **Paginación** con navegación intuitiva
- **Acciones por carro**:
  - Editar información
  - Eliminar (Soft Delete)
  - Ver detalles

### 📊 **Auditoría**
- **Historial completo** de todos los cambios
- **Filtros específicos**:
  - Por ID de carro
  - Por tipo de acción (CREATE, UPDATE, DELETE, RESTORE)
  - Por rango de fechas
- **Información detallada**:
  - Usuario que realizó el cambio
  - Campo modificado
  - Valores anterior y nuevo
  - Timestamp del cambio

### 👥 **Usuarios** (Solo Administradores)
- **Lista de usuarios** con roles
- **Crear nuevos usuarios**
- **Editar usuarios existentes**
- **Gestión de permisos**

## 🎨 Características de Diseño

### **Responsive Design**
- **Desktop**: Interfaz completa con sidebar
- **Tablet**: Layout adaptado con navegación optimizada
- **Mobile**: Diseño vertical con navegación táctil

### **Tema Visual**
- **Colores profesionales**: Azul como color principal
- **Tipografía moderna**: Inter para mejor legibilidad
- **Espaciado consistente**: Sistema de espaciado uniforme
- **Sombras sutiles**: Efectos de profundidad elegantes

### **Interactividad**
- **Animaciones suaves**: Transiciones CSS para mejor UX
- **Estados hover**: Feedback visual en elementos interactivos
- **Loading states**: Indicadores de carga
- **Toast notifications**: Notificaciones no intrusivas

## 🔧 Configuración Avanzada

### **Personalización de Colores**

Edita las variables CSS en `styles.css`:

```css
:root {
    --primary-color: #2563eb;      /* Color principal */
    --success-color: #10b981;      /* Color de éxito */
    --warning-color: #f59e0b;      /* Color de advertencia */
    --error-color: #ef4444;        /* Color de error */
    /* ... más variables */
}
```

### **Configuración de Paginación**

Modifica `config.js`:

```javascript
const CONFIG = {
    DEFAULT_PAGE_SIZE: 10,    // Elementos por página
    MAX_PAGE_SIZE: 100,       // Máximo de elementos
    // ... más configuración
};
```

## 🐛 Solución de Problemas

### **Error de CORS**
Si encuentras errores de CORS, asegúrate de que tu API tenga configurado CORS correctamente:

```python
# En tu API FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especifica dominios exactos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### **Error de Conexión**
1. Verifica que la API esté ejecutándose
2. Confirma la URL en `config.js`
3. Revisa la consola del navegador para errores

### **Problemas de Autenticación**
1. Verifica que el token JWT sea válido
2. Revisa la configuración de JWT en la API
3. Limpia el localStorage del navegador

## 📈 Próximas Mejoras

- [ ] **Exportación de datos** en múltiples formatos
- [ ] **Gráficos interactivos** en el dashboard
- [ ] **Búsqueda global** en toda la aplicación
- [ ] **Tema oscuro** como opción
- [ ] **Notificaciones push** para cambios importantes
- [ ] **Modo offline** con sincronización
- [ ] **PWA** (Progressive Web App)

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

---

**¡Disfruta usando el Sistema de Gestión de Venta de Carros!** 🚗✨
