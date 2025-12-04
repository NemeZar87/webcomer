import os

#se ejecuta esto despues de q se haya inyectado la variable en wsgi.py
# 1. Leemos la variable de entorno 'CONFIG_ENV' para determinar el entorno actual de configuración. Si no está definida, asumimos 'local' por defecto.
# Esto permite que el entorno local sea el predeterminado si no se especifica otro.
ENVIRONMENT = os.environ.get('CONFIG_ENV', 'local')

if ENVIRONMENT == 'local':
    # 2. Si es 'local', cargamos toda la configuración del archivo 'local.py'.
    from .local_settings import *
elif ENVIRONMENT == 'servidor':
    # 3. Si es 'servidor', cargamos toda la configuración del archivo 'servidor.py'.
    from .servidor_settings import *
else:
    # 4. (Opcional) Si la variable tiene un valor desconocido, lanzamos un error.
    raise ValueError(f"Configuración de entorno desconocida: {ENVIRONMENT}")