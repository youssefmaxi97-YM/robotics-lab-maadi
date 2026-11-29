from .base import *  # noqa: F403, F401

DEBUG = True
SECRET_KEY = "django-insecure-robotics-lab-maadi-local-dev-secret-key"
ALLOWED_HOSTS = ["*"]
CORS_ALLOW_ALL_ORIGINS = True
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
