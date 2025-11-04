from django.shortcuts import render
from cuenta.models import Perfil

# Create your views here.
def index(request):
    perfil = None
    if request.user.is_authenticated:
        try:
            perfil = request.user.perfil
        except Perfil.DoesNotExist:
            perfil = None
    return render(request, 'principal/index.html', {'perfil': perfil})

def vista_contacto(request):
    perfil = None
    if request.user.is_authenticated:
        try:
            perfil = request.user.perfil
        except Perfil.DoesNotExist:
            perfil = None
    return render(request, 'principal/contacto_princ.html', {'perfil': perfil})


def vista_nosotros(request):
    perfil = None
    if request.user.is_authenticated:
        try:
            perfil = request.user.perfil
        except Perfil.DoesNotExist:
            perfil = None
    return render(request, 'principal/nosotros_princ.html', {'perfil': perfil})