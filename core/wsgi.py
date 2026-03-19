import os
from django.core.wsgi import get_wsgi_application

# Debe decir así:
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

application = get_wsgi_application()

app = application