from django.shortcuts import render
from django.contrib.auth import login, logout, authenticate

# Importamos messages para mostrar mensajes flash al usuario
from django.contrib import messages

# Importamos el decorador login_required lo q hace es proteger la vista de perfil en caso
# de que un usuario no haya iniciado sesion y quiera acceder a la vista de perfil
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegistroForm, FotoPerfilForm

from django.conf import settings

################### SERVICIOS ###################
from .services.registro_services import guardar_registro
from .services.perfil_services import actualizar_foto_perfil

# Create your views here.

import os

def vista_inicio_sesion(request):
    """Vista para que el usuario inicie sesión."""
    if request.method == 'POST':
        user = authenticate(request, username = request.POST.get('username'), password = request.POST.get('password'))
        if user is not None:
            login(request, user)
            return redirect('principal:inicio')  # Redirige a la página principal después de iniciar sesión
        else:
            return render(request, 'cuenta/inicio_sesion_cuenta.html', {'errors': 'Usuario o contraseña incorrectos.'})
    return render(request, 'cuenta/inicio_sesion_cuenta.html')

def vista_registro(request):
    """Vista para que el usuario se registre."""
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = guardar_registro(form)
            messages.success(request, "Registro exitoso. Ahora podés iniciar sesión.")
            return redirect('cuenta:inicio_sesion')
        else:
            ctx = {
                'form': form,
            }
            return render(request, 'cuenta/Registro_cuenta.html', ctx)
    else:
        form = RegistroForm()
    return render(request, 'cuenta/Registro_cuenta.html', {'form': form})


def vista_perfil(request):
    """Vista para que el usuario pueda ver y actualizar su perfil."""
    if not request.user.is_authenticated:
        messages.warning(request, "Tenés que iniciar sesión para acceder al perfil.")
        return redirect('cuenta:inicio_sesion')
    
    perfil = request.user.perfil
    if request.method == 'POST':
        foto_vieja = perfil.foto_perfil.name
        form = FotoPerfilForm(request.POST, request.FILES, instance=perfil)
        if form.is_valid():
            nueva_foto = form.cleaned_data.get('foto_perfil')
            if not nueva_foto:
                messages.info(request, "No se seleccionó una nueva foto.")
                return redirect('cuenta:perfil')
            else:
                try:
                    tag_mensaje = actualizar_foto_perfil(perfil, nueva_foto, foto_vieja)

                    if tag_mensaje['tag'] == 'error':
                        messages.error(request, tag_mensaje['message'])
                    elif tag_mensaje['tag'] == 'success':
                        messages.success(request, tag_mensaje['message'])
                    elif tag_mensaje['tag'] == 'info':
                        messages.info(request, tag_mensaje['message'])
                    
                    return redirect('cuenta:perfil')
                except Exception as e:
                    messages.error(request, f"Error al actualizar la foto de perfil: {e}")
    else:
        form = FotoPerfilForm(instance=perfil)

    return render(request, 'cuenta/perfil_cuenta.html', {
        'form': form,
        'perfil': perfil
    })

