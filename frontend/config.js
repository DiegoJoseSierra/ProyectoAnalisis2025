// Configuración del Frontend
const CONFIG = {
    // URL base de la API
    API_BASE_URL: 'http://localhost:8000/api/v1',
    
    // Configuración de paginación
    DEFAULT_PAGE_SIZE: 10,
    MAX_PAGE_SIZE: 100,
    
    // Configuración de cache
    CACHE_DURATION: 5 * 60 * 1000, // 5 minutos
    
    // Configuración de notificaciones
    TOAST_DURATION: 5000, // 5 segundos
    
    // Configuración de la interfaz
    THEME: {
        primaryColor: '#2563eb',
        successColor: '#10b981',
        warningColor: '#f59e0b',
        errorColor: '#ef4444',
        backgroundColor: '#f8fafc',
        surfaceColor: '#ffffff',
        textPrimary: '#1e293b',
        textSecondary: '#64748b'
    },
    
    // Configuración de validación
    VALIDATION: {
        minPasswordLength: 6,
        minUsernameLength: 3,
        maxStringLength: 100,
        minYear: 1900,
        maxYear: new Date().getFullYear() + 1
    },
    
    // Configuración de exportación
    EXPORT: {
        formats: ['csv', 'json', 'xlsx'],
        defaultFormat: 'csv'
    }
};

// Función para obtener la configuración
function getConfig() {
    return CONFIG;
}

// Función para actualizar la URL de la API
function setApiBaseUrl(url) {
    CONFIG.API_BASE_URL = url;
}

// Función para obtener la URL de la API
function getApiBaseUrl() {
    return CONFIG.API_BASE_URL;
}

// Exportar configuración para uso en otros archivos
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { CONFIG, getConfig, setApiBaseUrl, getApiBaseUrl };
}
