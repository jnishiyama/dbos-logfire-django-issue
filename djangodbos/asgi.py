"""
ASGI config for djangodbos project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os
from django.conf import settings
import logfire
from django.core.asgi import get_asgi_application

logfire.configure(
    token=settings.LOGFIRE_API_KEY,
    # environment=settings.ENV_NAME,
    service_name="web",
)
logfire.instrument_django()
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "djangodbos.settings")

application = get_asgi_application()
