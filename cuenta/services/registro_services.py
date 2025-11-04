from django.db import transaction, IntegrityError

import logging

from django.forms import ModelForm

# Configuración básica de logging
logger = logging.getLogger(__name__) # Logger específico para este módulo lo que hace es registrar eventos que ocurren durante la ejecución del código.

@transaction.atomic # Asegura que todas las operaciones dentro de esta función sean atómicas. o sea si algo falla, nada se guarda.
def guardar_registro(form: ModelForm) -> object:
    """
    Servicio de registro que asegura la atomicidad (todo se guarda o nada se guarda).
    Se enfoca en la persistencia del objeto usuario en la base de datos.
    Args:
    form: El objeto ModelForm de Django ya validado.
    Returns:
    El objeto usuario (User) creado.
    Raises:
    Exception: Si hay un error de integridad de datos (ej. usuario duplicado) 
    o un fallo inesperado.
    """
    try:
        # 1. PERSISTENCIA: Guarda el objeto de usuario en la base de datos.
        usuario = form.save()
        # 2. LÓGICA DE NEGOCIO POST-GUARDADO: 
        # (Aquí se podría añadir lógica como inicializar un perfil o enviar una notificación)
        logger.info(f"Registro exitoso para el usuario {usuario.username}.")
        return usuario
    except IntegrityError as e:
        # Captura errores como email o nombre de usuario duplicado.
        logger.error(f"Error de Integridad durante el registro: {e}")
        # Relanzamos una excepción limpia con un mensaje amigable.
        raise Exception("Error de datos. El usuario o email podría ya existir.")
    except Exception as e:
        # Captura cualquier otro fallo durante la transacción.
        logger.error(f"Fallo no especificado en el servicio de registro: {e}")
        raise Exception("Fallo en el servicio de registro. Intente nuevamente.")