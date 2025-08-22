from .base import *  # noqa

DEBUG = bool(int(os.getenv("DEBUG", "0")))

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = False  # App Runner/ALB handles TLS
