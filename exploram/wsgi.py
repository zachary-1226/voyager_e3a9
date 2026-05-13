"""
WSGI entry point for web applications.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'exploram.settings')

application = get_wsgi_application()
