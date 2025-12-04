import os
from django.conf import settings
from django.contrib import messages


def actualizar_foto_perfil(perfil, nueva_foto, foto_vieja):
    """Actualiza la foto de perfil del usuario, eliminando la anterior si existe."""
    if nueva_foto:
        # Guardamos la ruta absoluta de la foto anterior si no es default
        print(perfil.foto_perfil.name + " - print 1 verificar condicion.")
        if perfil.foto_perfil.name != 'fotos_perfil/default.jpg':
            ruta_antigua = os.path.join(settings.MEDIA_ROOT, foto_vieja)
        else:
            ruta_antigua = None

        # Asignamos la nueva foto y guardamos el perfil
        perfil.foto_perfil = nueva_foto
        perfil.save()

        # Borramos solo el archivo anterior si existe
        if ruta_antigua and os.path.isfile(ruta_antigua):
            try:
                os.remove(ruta_antigua)
            except Exception as e:
                return {"tag": "error", "message": f"Error al eliminar la foto anterior: {e}"}
        else:
            return {"tag": "info", "message": "No había una foto anterior para eliminar."}
        return {"tag": "success", "message": "Foto de perfil actualizada correctamente."}
    else:
        return {"tag": "error", "message": "No se seleccionó una nueva foto."}
