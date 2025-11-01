from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomUserCreationForm

# Create your views here.

@login_required
def dashboard(request):
    user_enrollments = []
    context = {
        'user_enrollments': user_enrollments,
        'overall_progress': 25,  # Ejemplo
        'completed_courses': 0,   # Ejemplo
        'streak_days': 3,         # Ejemplo
        'motivation_message': '¡Sigue así! Cada línea de código te acerca a ser un experto.'
    }
    return render(request, 'users/dashboard.html')

@login_required
def profile(request):
    context = {
        'completed_lessons': 5,   # Ejemplo
        'active_courses': 2,      # Ejemplo
    }
    return render(request, 'users/profile.html')

def custom_login(request):
    from django.contrib.auth.views import LoginView
    return LoginView.as_view(template_name='registration/login.html')(request)

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            
            # Guardar campos adicionales en la sesión (solución temporal)
            request.session['age_group'] = form.cleaned_data.get('age_group')
            request.session['parent_email'] = form.cleaned_data.get('parent_email')
            
            messages.success(request, '¡Registro exitoso! Bienvenido a PixelKids')
            return redirect('users:dashboard')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})

def custom_logout(request):
    logout(request)
    messages.success(request, 'Has cerrado sesión exitosamente.')
    return redirect('landing:home')