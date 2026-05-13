"""
ASGI entry point for web applications.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'exploram.settings')

application = get_asgi_application()
