import os
from .base import *  # noqa: F403, F401

DEBUG = os.environ.get("DEBUG", "False").lower() in ("true", "1", "yes")

# Render proxy SSL header support
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
USE_X_FORWARDED_HOST = True

if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
