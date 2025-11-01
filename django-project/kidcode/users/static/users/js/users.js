// Funcionalidades específicas para la app de usuarios
class UserDashboard {
    constructor() {
        this.init();
    }

    init() {
        this.setupProgressAnimations();
        this.setupChartIfNeeded();
    }

    setupProgressAnimations() {
        // Animar las barras de progreso en las tarjetas de curso
        document.querySelectorAll('.progress-bar').forEach(bar => {
            const progress = bar.getAttribute('data-progress') || '0';
            setTimeout(() => {
                bar.style.width = progress + '%';
            }, 500);
        });
    }

    setupChartIfNeeded() {
        // Si hay un gráfico en el dashboard, inicializarlo
        const progressChart = document.getElementById('progressChart');
        if (progressChart) {
            this.initializeProgressChart();
        }
    }

    initializeProgressChart() {
        // Aquí se puede inicializar un gráfico con Chart.js o similar
        console.log('Inicializando gráfico de progreso...');
    }
}

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', function() {
    new UserDashboard();
});