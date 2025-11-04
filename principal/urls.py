from django.urls import path
from . import views

# Namespace para las URLs de la app principal
app_name = 'principal'

urlpatterns = [
    path('', views.index, name="inicio"),
    path('contacto/', views.vista_contacto, name="contacto"),
    path('nosotros/', views.vista_nosotros, name="nosotros"),
]