// Función para esperar a que el DOM esté listo
function domReady(callback) {
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', callback);
    } else {
        callback();
    }
}

// FAQ Accordion
function initFAQ() {
    const faqQuestions = document.querySelectorAll('.faq-question');
    faqQuestions.forEach(question => {
        question.addEventListener('click', () => {
            const answer = question.nextElementSibling;
            const toggle = question.querySelector('.faq-toggle');
            
            // Cerrar otros FAQs
            document.querySelectorAll('.faq-answer').forEach(item => {
                if (item !== answer) item.classList.remove('active');
            });
            
            document.querySelectorAll('.faq-toggle').forEach(item => {
                if (item !== toggle) item.classList.remove('active');
            });
            
            // Alternar FAQ actual
            answer.classList.toggle('active');
            toggle.classList.toggle('active');
        });
    });
}

// Navegación entre páginas (demo)
function initPageNavigation() {
    document.querySelectorAll('a[href="#"]').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            
            if (link.textContent.includes('Enroll') || link.textContent.includes('Start Free Trial')) {
                document.getElementById('landing-page').style.display = 'none';
                document.getElementById('course-intro-page').style.display = 'block';
                window.scrollTo(0, 0);
            } else if (link.textContent.includes('My Courses') || link.textContent.includes('CodeKids')) {
                document.getElementById('landing-page').style.display = 'block';
                document.getElementById('course-intro-page').style.display = 'none';
                window.scrollTo(0, 0);
            }
        });
    });
}

// Inicialización cuando el DOM está listo
domReady(() => {
    initFAQ();
    initPageNavigation();
    
    // Animación de la barra de progreso
    const progressBar = document.querySelector('.progress-bar');
    if (progressBar) {
        setTimeout(() => {
            progressBar.style.width = '25%';
        }, 500);
    }
});