from django.urls import path

# Importa las funciones necesarias para servir archivos multimedia en desarrollo
from django.conf.urls.static import static

# Importa la configuración de settings para acceder a las variables MEDIA_URL y MEDIA_ROOT
from django.conf import settings
# Importa la vista de cierre de sesión proporcionada por Django
from django.contrib.auth.views import LogoutView
from . import views

# Namespace para las URLs de la app cuenta
# Esto es útil para referenciar las URLs de esta app en otras partes del proyecto
app_name = 'cuenta'

urlpatterns = [
    path('inicio_sesion/', views.vista_inicio_sesion, name='inicio_sesion'),
    # Ruta para cerrar sesión utilizando la vista LogoutView de Django
    path('cerrar_sesion/', LogoutView.as_view(next_page="cuenta:inicio_sesion"), name='cerrar_sesion'),
    path('registro/', views.vista_registro, name='registro'),
    path('perfil/', views.vista_perfil, name='perfil'),
]
