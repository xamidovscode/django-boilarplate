from decouple import config, Csv

from .base import *  # noqa

###################################################################
# General
###################################################################

DEBUG = False

# Vergul bilan ajratilgan domenlar: ALLOWED_HOSTS=api.example.com,example.com
ALLOWED_HOSTS = config("ALLOWED_HOSTS", default="*", cast=Csv())

###################################################################
# Django security
###################################################################

# Nginx SSL'ni terminate qiladi va X-Forwarded-Proto sarlavhasini yuboradi.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Agar nginx HTTP->HTTPS redirect qilmasa, buni 1 ga qo'ying.
SECURE_SSL_REDIRECT = config("SECURE_SSL_REDIRECT", default=False, cast=bool)

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# HSTS — domen to'liq HTTPS'ga o'tgach yoqing.
SECURE_HSTS_SECONDS = config("SECURE_HSTS_SECONDS", default=0, cast=int)
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# CSRF_TRUSTED_ORIGINS=https://api.example.com,https://example.com
CSRF_TRUSTED_ORIGINS = config(
    "CSRF_TRUSTED_ORIGINS",
    default="",
    cast=Csv(),
)

###################################################################
# CORS
###################################################################

# CORS_ALLOWED_ORIGINS=https://example.com,https://admin.example.com
CORS_ALLOWED_ORIGINS = config("CORS_ALLOWED_ORIGINS", default="", cast=Csv())
CORS_ALLOW_CREDENTIALS = True

ROOT_URLCONF = "config.urls"

REST_FRAMEWORK['DEFAULT_RENDERER_CLASSES'] = (
    'rest_framework.renderers.JSONRenderer',
)
