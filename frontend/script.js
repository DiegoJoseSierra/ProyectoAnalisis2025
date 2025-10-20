// Configuración de la API
const API_BASE_URL = 'http://localhost:8000/api/v1';
let currentUser = null;
let authToken = null;
let currentPage = 1;
let pageSize = 10;
let totalPages = 1;

// Estado de la aplicación
let carros = [];
let auditLogs = [];
let users = [];

// Inicialización
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    setupEventListeners();
    checkAuthStatus();
});

function initializeApp() {
    // Verificar si hay token guardado
    const savedToken = localStorage.getItem('authToken');
    if (savedToken) {
        authToken = savedToken;
        loadUserProfile();
    }
}

function setupEventListeners() {
    // Navegación
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const section = this.getAttribute('data-section');
            showSection(section);
        });
    });

    // Cerrar modales al hacer clic fuera
    window.addEventListener('click', function(e) {
        if (e.target.classList.contains('modal')) {
            closeAllModals();
        }
    });
}

// ==================== AUTENTICACIÓN ====================

async function login() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    if (!username || !password) {
        showToast('Por favor completa todos los campos', 'error');
        return;
    }

    try {
        showLoading(true);
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ username, password })
        });

        if (response.ok) {
            const data = await response.json();
            authToken = data.access_token;
            localStorage.setItem('authToken', authToken);
            
            await loadUserProfile();
            showToast('Inicio de sesión exitoso', 'success');
        } else {
            const error = await response.json();
            showToast(error.detail || 'Error al iniciar sesión', 'error');
        }
    } catch (error) {
        showToast('Error de conexión', 'error');
    } finally {
        showLoading(false);
    }
}

async function logout() {
    authToken = null;
    currentUser = null;
    localStorage.removeItem('authToken');
    
    document.getElementById('loginForm').style.display = 'flex';
    document.getElementById('userInfo').style.display = 'none';
    document.getElementById('userName').textContent = '';
    
    showToast('Sesión cerrada', 'info');
    showSection('dashboard');
}

async function loadUserProfile() {
    if (!authToken) return;

    try {
        const response = await fetch(`${API_BASE_URL}/auth/me`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });

        if (response.ok) {
            currentUser = await response.json();
            document.getElementById('userName').textContent = currentUser.username;
            document.getElementById('loginForm').style.display = 'none';
            document.getElementById('userInfo').style.display = 'flex';
            
            // Mostrar botón de agregar usuario solo para admins
            if (currentUser.is_admin) {
                document.getElementById('addUserBtn').style.display = 'inline-flex';
            }
            
            // Cargar datos iniciales
            loadDashboard();
        } else {
            logout();
        }
    } catch (error) {
        console.error('Error loading user profile:', error);
        logout();
    }
}

function checkAuthStatus() {
    if (authToken) {
        loadUserProfile();
    } else {
        showSection('dashboard');
    }
}

// ==================== NAVEGACIÓN ====================

function showSection(sectionName) {
    // Ocultar todas las secciones
    document.querySelectorAll('.section').forEach(section => {
        section.classList.remove('active');
    });

    // Remover clase active de todos los nav-links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
    });

    // Mostrar sección seleccionada
    document.getElementById(sectionName).classList.add('active');
    
    // Activar nav-link correspondiente
    document.querySelector(`[data-section="${sectionName}"]`).classList.add('active');

    // Cargar datos según la sección
    switch (sectionName) {
        case 'dashboard':
            loadDashboard();
            break;
        case 'carros':
            loadCarros();
            break;
        case 'auditoria':
            loadAuditLogs();
            break;
        case 'usuarios':
            loadUsers();
            break;
    }
}

// ==================== DASHBOARD ====================

async function loadDashboard() {
    if (!authToken) return;

    try {
        showLoading(true);
        
        // Cargar estadísticas
        const [carrosResponse, disponiblesResponse] = await Promise.all([
            fetch(`${API_BASE_URL}/carros/?limit=1000`, {
                headers: { 'Authorization': `Bearer ${authToken}` }
            }),
            fetch(`${API_BASE_URL}/carros/disponibles/`, {
                headers: { 'Authorization': `Bearer ${authToken}` }
            })
        ]);

        if (carrosResponse.ok && disponiblesResponse.ok) {
            const carrosData = await carrosResponse.json();
            const disponiblesData = await disponiblesResponse.json();

            // Actualizar estadísticas
            document.getElementById('totalCarros').textContent = carrosData.total;
            document.getElementById('carrosDisponibles').textContent = disponiblesData.length;
            document.getElementById('carrosVendidos').textContent = carrosData.total - disponiblesData.length;
            
            // Contar marcas únicas
            const marcas = new Set(carrosData.items.map(carro => carro.marca_auto));
            document.getElementById('totalMarcas').textContent = marcas.size;

            // Mostrar carros recientes
            displayRecentCarros(carrosData.items.slice(0, 5));
        }
    } catch (error) {
        showToast('Error al cargar dashboard', 'error');
    } finally {
        showLoading(false);
    }
}

function displayRecentCarros(carros) {
    const container = document.getElementById('carrosRecientes');
    container.innerHTML = '';

    if (carros.length === 0) {
        container.innerHTML = '<p>No hay carros registrados</p>';
        return;
    }

    carros.forEach(carro => {
        const carroElement = document.createElement('div');
        carroElement.className = 'recent-item';
        carroElement.innerHTML = `
            <div class="recent-info">
                <h4>${carro.marca_auto}</h4>
                <p>Serie: ${carro.numero_serie} | Año: ${new Date(carro.año_modelo).getFullYear()}</p>
            </div>
            <div class="recent-status">
                <span class="status-badge ${carro.disponible ? 'status-available' : 'status-sold'}">
                    ${carro.disponible ? 'Disponible' : 'Vendido'}
                </span>
            </div>
        `;
        container.appendChild(carroElement);
    });
}

// ==================== GESTIÓN DE CARROS ====================

async function loadCarros() {
    if (!authToken) return;

    try {
        showLoading(true);
        
        const filters = getCarrosFilters();
        const queryParams = new URLSearchParams();
        
        Object.entries(filters).forEach(([key, value]) => {
            if (value !== null && value !== '') {
                queryParams.append(key, value);
            }
        });
        
        queryParams.append('skip', (currentPage - 1) * pageSize);
        queryParams.append('limit', pageSize);

        const response = await fetch(`${API_BASE_URL}/carros/?${queryParams}`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });

        if (response.ok) {
            const data = await response.json();
            carros = data.items;
            totalPages = data.pages;
            
            displayCarros(carros);
            displayPagination(data);
        } else {
            showToast('Error al cargar carros', 'error');
        }
    } catch (error) {
        showToast('Error de conexión', 'error');
    } finally {
        showLoading(false);
    }
}

function getCarrosFilters() {
    return {
        marca: document.getElementById('searchMarca').value,
        numero_serie: document.getElementById('searchSerie').value,
        disponible: document.getElementById('filterDisponible').value,
        año_min: document.getElementById('filterAñoMin').value,
        año_max: document.getElementById('filterAñoMax').value
    };
}

function displayCarros(carros) {
    const container = document.getElementById('carrosList');
    container.innerHTML = '';

    if (carros.length === 0) {
        container.innerHTML = '<div class="empty-state"><p>No se encontraron carros</p></div>';
        return;
    }

    carros.forEach(carro => {
        const carroElement = document.createElement('div');
        carroElement.className = 'carro-item';
        carroElement.innerHTML = `
            <div class="carro-info">
                <h4>${carro.marca_auto}</h4>
                <div class="carro-details">
                    <span><strong>Serie:</strong> ${carro.numero_serie}</span>
                    <span><strong>Año:</strong> ${new Date(carro.año_modelo).getFullYear()}</span>
                    <span><strong>Creado:</strong> ${new Date(carro.fecha_creacion).toLocaleDateString()}</span>
                </div>
            </div>
            <div class="carro-actions">
                <span class="status-badge ${carro.disponible ? 'status-available' : 'status-sold'}">
                    ${carro.disponible ? 'Disponible' : 'Vendido'}
                </span>
                <button class="btn-secondary" onclick="editCarro(${carro.id})">
                    <i class="fas fa-edit"></i>
                </button>
                <button class="btn-secondary" onclick="deleteCarro(${carro.id})">
                    <i class="fas fa-trash"></i>
                </button>
            </div>
        `;
        container.appendChild(carroElement);
    });
}

function displayPagination(data) {
    const container = document.getElementById('pagination');
    container.innerHTML = '';

    if (data.pages <= 1) return;

    // Botón anterior
    const prevBtn = document.createElement('button');
    prevBtn.textContent = 'Anterior';
    prevBtn.disabled = !data.has_prev;
    prevBtn.onclick = () => {
        if (data.has_prev) {
            currentPage--;
            loadCarros();
        }
    };
    container.appendChild(prevBtn);

    // Números de página
    for (let i = 1; i <= data.pages; i++) {
        const pageBtn = document.createElement('button');
        pageBtn.textContent = i;
        pageBtn.className = i === currentPage ? 'active' : '';
        pageBtn.onclick = () => {
            currentPage = i;
            loadCarros();
        };
        container.appendChild(pageBtn);
    }

    // Botón siguiente
    const nextBtn = document.createElement('button');
    nextBtn.textContent = 'Siguiente';
    nextBtn.disabled = !data.has_next;
    nextBtn.onclick = () => {
        if (data.has_next) {
            currentPage++;
            loadCarros();
        }
    };
    container.appendChild(nextBtn);
}

function filterCarros() {
    currentPage = 1;
    loadCarros();
}

function clearFilters() {
    document.getElementById('searchMarca').value = '';
    document.getElementById('searchSerie').value = '';
    document.getElementById('filterDisponible').value = '';
    document.getElementById('filterAñoMin').value = '';
    document.getElementById('filterAñoMax').value = '';
    currentPage = 1;
    loadCarros();
}

// ==================== MODAL DE CARROS ====================

function openCarroModal(carroId = null) {
    if (!authToken) {
        showToast('Debes iniciar sesión', 'error');
        return;
    }

    const modal = document.getElementById('carroModal');
    const title = document.getElementById('carroModalTitle');
    const form = document.getElementById('carroForm');

    if (carroId) {
        title.textContent = 'Editar Carro';
        loadCarroForEdit(carroId);
    } else {
        title.textContent = 'Nuevo Carro';
        form.reset();
    }

    modal.style.display = 'block';
}

function closeCarroModal() {
    document.getElementById('carroModal').style.display = 'none';
}

async function loadCarroForEdit(carroId) {
    try {
        const response = await fetch(`${API_BASE_URL}/carros/${carroId}`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });

        if (response.ok) {
            const carro = await response.json();
            document.getElementById('carroId').value = carro.id;
            document.getElementById('marcaAuto').value = carro.marca_auto;
            document.getElementById('numeroSerie').value = carro.numero_serie;
            document.getElementById('añoModelo').value = carro.año_modelo;
            document.getElementById('disponible').value = carro.disponible.toString();
        }
    } catch (error) {
        showToast('Error al cargar carro', 'error');
    }
}

async function saveCarro() {
    const form = document.getElementById('carroForm');
    const formData = new FormData(form);
    
    const carroData = {
        marca_auto: document.getElementById('marcaAuto').value,
        numero_serie: parseInt(document.getElementById('numeroSerie').value),
        año_modelo: document.getElementById('añoModelo').value,
        disponible: document.getElementById('disponible').value === 'true'
    };

    const carroId = document.getElementById('carroId').value;
    const isEdit = carroId !== '';

    try {
        showLoading(true);
        
        const response = await fetch(
            `${API_BASE_URL}/carros/${isEdit ? carroId : ''}`,
            {
                method: isEdit ? 'PUT' : 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${authToken}`
                },
                body: JSON.stringify(carroData)
            }
        );

        if (response.ok) {
            showToast(`Carro ${isEdit ? 'actualizado' : 'creado'} exitosamente`, 'success');
            closeCarroModal();
            loadCarros();
            loadDashboard();
        } else {
            const error = await response.json();
            showToast(error.detail || 'Error al guardar carro', 'error');
        }
    } catch (error) {
        showToast('Error de conexión', 'error');
    } finally {
        showLoading(false);
    }
}

async function editCarro(carroId) {
    openCarroModal(carroId);
}

async function deleteCarro(carroId) {
    if (!confirm('¿Estás seguro de que quieres eliminar este carro?')) {
        return;
    }

    try {
        showLoading(true);
        
        const response = await fetch(`${API_BASE_URL}/carros/${carroId}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${authToken}` }
        });

        if (response.ok) {
            showToast('Carro eliminado exitosamente', 'success');
            loadCarros();
            loadDashboard();
        } else {
            const error = await response.json();
            showToast(error.detail || 'Error al eliminar carro', 'error');
        }
    } catch (error) {
        showToast('Error de conexión', 'error');
    } finally {
        showLoading(false);
    }
}

// ==================== AUDITORÍA ====================

async function loadAuditLogs() {
    if (!authToken) return;

    try {
        showLoading(true);
        
        const filters = getAuditFilters();
        const queryParams = new URLSearchParams();
        
        Object.entries(filters).forEach(([key, value]) => {
            if (value !== null && value !== '') {
                queryParams.append(key, value);
            }
        });

        const response = await fetch(`${API_BASE_URL}/carros/audit?${queryParams}`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });

        if (response.ok) {
            const data = await response.json();
            auditLogs = data;
            displayAuditLogs(auditLogs);
        } else {
            showToast('Error al cargar auditoría', 'error');
        }
    } catch (error) {
        showToast('Error de conexión', 'error');
    } finally {
        showLoading(false);
    }
}

function getAuditFilters() {
    return {
        carro_id: document.getElementById('auditCarroId').value,
        accion: document.getElementById('auditAccion').value,
        fecha_inicio: document.getElementById('auditFechaInicio').value,
        fecha_fin: document.getElementById('auditFechaFin').value
    };
}

function displayAuditLogs(logs) {
    const container = document.getElementById('auditList');
    container.innerHTML = '';

    if (logs.length === 0) {
        container.innerHTML = '<div class="empty-state"><p>No se encontraron registros de auditoría</p></div>';
        return;
    }

    logs.forEach(log => {
        const logElement = document.createElement('div');
        logElement.className = 'audit-item';
        logElement.innerHTML = `
            <div class="audit-header">
                <span class="audit-action ${log.accion.toLowerCase()}">${log.accion}</span>
                <span class="audit-date">${new Date(log.fecha_cambio).toLocaleString()}</span>
            </div>
            <div class="audit-details">
                <p><strong>Carro ID:</strong> ${log.carro_id}</p>
                ${log.campo_modificado ? `<p><strong>Campo:</strong> ${log.campo_modificado}</p>` : ''}
                ${log.valor_anterior ? `<p><strong>Valor anterior:</strong> ${log.valor_anterior}</p>` : ''}
                ${log.valor_nuevo ? `<p><strong>Valor nuevo:</strong> ${log.valor_nuevo}</p>` : ''}
                <p><strong>Usuario:</strong> ${log.usuario || 'Sistema'}</p>
            </div>
        `;
        container.appendChild(logElement);
    });
}

function filterAudit() {
    loadAuditLogs();
}

function clearAuditFilters() {
    document.getElementById('auditCarroId').value = '';
    document.getElementById('auditAccion').value = '';
    document.getElementById('auditFechaInicio').value = '';
    document.getElementById('auditFechaFin').value = '';
    loadAuditLogs();
}

// ==================== GESTIÓN DE USUARIOS ====================

async function loadUsers() {
    if (!authToken || !currentUser?.is_admin) return;

    try {
        showLoading(true);
        
        const response = await fetch(`${API_BASE_URL}/auth/users/`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });

        if (response.ok) {
            const data = await response.json();
            users = data.items || data;
            displayUsers(users);
        } else {
            showToast('Error al cargar usuarios', 'error');
        }
    } catch (error) {
        showToast('Error de conexión', 'error');
    } finally {
        showLoading(false);
    }
}

function displayUsers(users) {
    const container = document.getElementById('usersList');
    container.innerHTML = '';

    if (users.length === 0) {
        container.innerHTML = '<div class="empty-state"><p>No hay usuarios registrados</p></div>';
        return;
    }

    users.forEach(user => {
        const userElement = document.createElement('div');
        userElement.className = 'user-item';
        userElement.innerHTML = `
            <div class="user-info-item">
                <h4>${user.username}</h4>
                <p>${user.email}</p>
            </div>
            <div class="user-actions">
                <span class="user-role ${user.is_admin ? 'admin' : 'user'}">
                    ${user.is_admin ? 'Administrador' : 'Usuario'}
                </span>
                <button class="btn-secondary" onclick="editUser(${user.id})">
                    <i class="fas fa-edit"></i>
                </button>
            </div>
        `;
        container.appendChild(userElement);
    });
}

function openUserModal(userId = null) {
    if (!authToken || !currentUser?.is_admin) {
        showToast('No tienes permisos para esta acción', 'error');
        return;
    }

    const modal = document.getElementById('userModal');
    const title = document.getElementById('userModalTitle');
    const form = document.getElementById('userForm');

    if (userId) {
        title.textContent = 'Editar Usuario';
        loadUserForEdit(userId);
    } else {
        title.textContent = 'Nuevo Usuario';
        form.reset();
    }

    modal.style.display = 'block';
}

function closeUserModal() {
    document.getElementById('userModal').style.display = 'none';
}

async function loadUserForEdit(userId) {
    // Implementar carga de usuario para edición
    showToast('Función en desarrollo', 'info');
}

async function saveUser() {
    // Implementar guardado de usuario
    showToast('Función en desarrollo', 'info');
}

async function editUser(userId) {
    openUserModal(userId);
}

// ==================== UTILIDADES ====================

function showLoading(show) {
    const spinner = document.getElementById('loadingSpinner');
    spinner.style.display = show ? 'flex' : 'none';
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icon = type === 'success' ? 'check-circle' : 
                 type === 'error' ? 'exclamation-circle' : 
                 type === 'warning' ? 'exclamation-triangle' : 'info-circle';
    
    toast.innerHTML = `
        <i class="fas fa-${icon}"></i>
        <span>${message}</span>
    `;
    
    container.appendChild(toast);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        toast.remove();
    }, 5000);
}

function closeAllModals() {
    document.querySelectorAll('.modal').forEach(modal => {
        modal.style.display = 'none';
    });
}

function exportData() {
    showToast('Función de exportación en desarrollo', 'info');
}

// ==================== FUNCIONES GLOBALES ====================

// Hacer funciones disponibles globalmente
window.login = login;
window.logout = logout;
window.showSection = showSection;
window.loadCarros = loadCarros;
window.filterCarros = filterCarros;
window.clearFilters = clearFilters;
window.openCarroModal = openCarroModal;
window.closeCarroModal = closeCarroModal;
window.saveCarro = saveCarro;
window.editCarro = editCarro;
window.deleteCarro = deleteCarro;
window.loadAuditLogs = loadAuditLogs;
window.filterAudit = filterAudit;
window.clearAuditFilters = clearAuditFilters;
window.loadUsers = loadUsers;
window.openUserModal = openUserModal;
window.closeUserModal = closeUserModal;
window.saveUser = saveUser;
window.editUser = editUser;
window.exportData = exportData;
