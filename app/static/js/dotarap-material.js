/**
 * DotarAP Material Design JavaScript
 * Funcionalidades inspiradas en AdminBSB Material Design
 */

document.addEventListener('DOMContentLoaded', function() {
    
    // Inicializar componentes
    initSidebar();
    initMaterialEffects();
    initFormValidation();
    initTooltips();
    
    /**
     * Inicializar sidebar
     */
    function initSidebar() {
        const sidebar = document.getElementById('leftsidebar');
        const content = document.querySelector('.content');
        const footer = document.querySelector('.footer-dotar');
        
        // Toggle sidebar en móvil
        const toggleBtn = document.querySelector('.navbar-toggle');
        if (toggleBtn) {
            toggleBtn.addEventListener('click', function() {
                sidebar.classList.toggle('show');
            });
        }
        
        // Cerrar sidebar al hacer click fuera en móvil
        document.addEventListener('click', function(e) {
            if (window.innerWidth <= 768) {
                if (!sidebar.contains(e.target) && !e.target.matches('.navbar-toggle')) {
                    sidebar.classList.remove('show');
                }
            }
        });
        
        // Responsive sidebar
        window.addEventListener('resize', function() {
            if (window.innerWidth > 768) {
                sidebar.classList.remove('show');
            }
        });
        
        // Activar elemento del menú actual
        const currentPath = window.location.pathname;
        const menuLinks = document.querySelectorAll('.menu a');
        
        menuLinks.forEach(link => {
            const parent = link.parentElement;
            parent.classList.remove('active');
            
            if (link.getAttribute('href') === currentPath) {
                parent.classList.add('active');
            }
        });
    }
    
    /**
     * Efectos Material Design
     */
    function initMaterialEffects() {
        // Efecto ripple en botones
        const buttons = document.querySelectorAll('.btn');
        buttons.forEach(button => {
            button.addEventListener('click', createRipple);
        });
        
        // Efecto focus en inputs
        const inputs = document.querySelectorAll('.form-control');
        inputs.forEach(input => {
            input.addEventListener('focus', function() {
                this.parentElement.classList.add('focused');
            });
            
            input.addEventListener('blur', function() {
                if (!this.value) {
                    this.parentElement.classList.remove('focused');
                }
            });
            
            // Inicializar estado si ya tiene valor
            if (input.value) {
                input.parentElement.classList.add('focused');
            }
        });
        
        // Animación de cards
        const cards = document.querySelectorAll('.card');
        cards.forEach((card, index) => {
            card.style.animationDelay = `${index * 0.1}s`;
            card.classList.add('fade-in-up');
        });
        
        // Animación de info-boxes
        const infoBoxes = document.querySelectorAll('.info-box');
        infoBoxes.forEach((box, index) => {
            box.style.animationDelay = `${index * 0.1}s`;
            box.classList.add('fade-in-up');
        });
    }
    
    /**
     * Crear efecto ripple
     */
    function createRipple(event) {
        const button = event.currentTarget;
        const circle = document.createElement('span');
        const diameter = Math.max(button.clientWidth, button.clientHeight);
        const radius = diameter / 2;
        
        const rect = button.getBoundingClientRect();
        circle.style.width = circle.style.height = `${diameter}px`;
        circle.style.left = `${event.clientX - rect.left - radius}px`;
        circle.style.top = `${event.clientY - rect.top - radius}px`;
        circle.classList.add('ripple');
        
        const ripple = button.getElementsByClassName('ripple')[0];
        if (ripple) {
            ripple.remove();
        }
        
        button.appendChild(circle);
        
        // Remover el elemento después de la animación
        setTimeout(() => {
            circle.remove();
        }, 600);
    }
    
    /**
     * Validación de formularios
     */
    function initFormValidation() {
        const forms = document.querySelectorAll('form');
        
        forms.forEach(form => {
            form.addEventListener('submit', function(e) {
                let isValid = true;
                const requiredFields = form.querySelectorAll('[required]');
                
                requiredFields.forEach(field => {
                    if (!field.value.trim()) {
                        isValid = false;
                        showFieldError(field, 'Este campo es requerido');
                    } else {
                        clearFieldError(field);
                    }
                });
                
                if (!isValid) {
                    e.preventDefault();
                    showAlert('Por favor, completa todos los campos requeridos', 'warning');
                }
            });
        });
    }
    
    /**
     * Mostrar error en campo
     */
    function showFieldError(field, message) {
        field.classList.add('is-invalid');
        
        let errorDiv = field.parentElement.querySelector('.invalid-feedback');
        if (!errorDiv) {
            errorDiv = document.createElement('div');
            errorDiv.className = 'invalid-feedback';
            field.parentElement.appendChild(errorDiv);
        }
        
        errorDiv.textContent = message;
    }
    
    /**
     * Limpiar error en campo
     */
    function clearFieldError(field) {
        field.classList.remove('is-invalid');
        const errorDiv = field.parentElement.querySelector('.invalid-feedback');
        if (errorDiv) {
            errorDiv.remove();
        }
    }
    
    /**
     * Mostrar alerta
     */
    function showAlert(message, type = 'info') {
        const alertHtml = `
            <div class="alert alert-${type} alert-dismissible fade show" role="alert">
                <i class="material-icons">${getAlertIcon(type)}</i>
                ${message}
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            </div>
        `;
        
        const container = document.querySelector('.content .container-fluid');
        const alertDiv = document.createElement('div');
        alertDiv.innerHTML = alertHtml;
        
        container.insertBefore(alertDiv.firstElementChild, container.firstChild);
        
        // Auto remover después de 5 segundos
        setTimeout(() => {
            const alert = container.querySelector('.alert');
            if (alert) {
                alert.remove();
            }
        }, 5000);
    }
    
    /**
     * Obtener icono para alerta
     */
    function getAlertIcon(type) {
        const icons = {
            'success': 'check_circle',
            'danger': 'error',
            'warning': 'warning',
            'info': 'info'
        };
        return icons[type] || 'info';
    }
    
    /**
     * Inicializar tooltips
     */
    function initTooltips() {
        // Inicializar tooltips de Bootstrap si están disponibles
        if (typeof bootstrap !== 'undefined' && bootstrap.Tooltip) {
            const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
            tooltipTriggerList.map(function (tooltipTriggerEl) {
                return new bootstrap.Tooltip(tooltipTriggerEl);
            });
        }
    }
    
    /**
     * Utilities globales
     */
    window.DotarAP = {
        showAlert: showAlert,
        showLoading: function(element) {
            element.classList.add('loading');
        },
        hideLoading: function(element) {
            element.classList.remove('loading');
        },
        
        // Confirmar acción
        confirm: function(message, callback) {
            if (confirm(message)) {
                callback();
            }
        },
        
        // Formatear números
        formatNumber: function(num) {
            return new Intl.NumberFormat('es-CO').format(num);
        },
        
        // Formatear moneda
        formatCurrency: function(amount) {
            return new Intl.NumberFormat('es-CO', {
                style: 'currency',
                currency: 'COP'
            }).format(amount);
        }
    };
});

// CSS para efecto ripple
const rippleCSS = `
.btn {
    position: relative;
    overflow: hidden;
}

.ripple {
    position: absolute;
    border-radius: 50%;
    background-color: rgba(255, 255, 255, 0.6);
    transform: scale(0);
    animation: ripple-animation 0.6s linear;
    pointer-events: none;
}

@keyframes ripple-animation {
    to {
        transform: scale(4);
        opacity: 0;
    }
}

.form-group {
    position: relative;
}

.form-control.is-invalid {
    border-color: #f44336;
    box-shadow: 0 0 0 3px rgba(244, 67, 54, 0.1);
}

.invalid-feedback {
    display: block;
    color: #f44336;
    font-size: 12px;
    margin-top: 5px;
}
`;

// Inyectar CSS dinámico
const style = document.createElement('style');
style.textContent = rippleCSS;
document.head.appendChild(style);
