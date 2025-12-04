"""
WSGI config for webcomer project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application

# --- INYECCIÓN DE LA VARIABLE CRÍTICA ---
os.environ['CONFIG_ENV'] = 'servidor'

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'webcomer.settings')

application = get_wsgi_application()
