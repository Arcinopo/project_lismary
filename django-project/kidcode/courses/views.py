from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def course_list(request):
    # Vista para listar todos los cursos
    return render(request, 'courses/course_list.html')

@login_required
def course_intro(request, course_slug):
    # Vista para la introducción de un curso específico
    context = {
        'course_slug': course_slug,
    }
    return render(request, 'courses/course_intro.html', context)

@login_required
def lesson_detail(request, course_slug, lesson_number):
    # Vista para el detalle de una lección
    context = {
        'course_slug': course_slug,
        'lesson_number': lesson_number,
    }
    return render(request, 'courses/lesson_detail.html', context)