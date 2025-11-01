// Carousel personalizado para actividades
class ActivitiesCarousel {
    constructor() {
        this.currentIndex = 0;
        this.init();
    }

    init() {
        const carousel = document.getElementById('activitiesCarousel');
        if (!carousel) return;

        this.items = carousel.querySelectorAll('.carousel-item');
        this.updateCarousel();

        // Navegación personalizada si es necesaria
        this.setupCustomNavigation();
    }

    updateCarousel() {
        this.items.forEach((item, index) => {
            item.classList.toggle('active', index === this.currentIndex);
        });
    }

    setupCustomNavigation() {
        // Aquí puedes agregar navegación personalizada si Bootstrap no es suficiente
        console.log('Carousel de actividades inicializado');
    }
}

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', function() {
    new ActivitiesCarousel();
});