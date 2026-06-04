from importlib.util import find_spec

from .base import *
from django.conf import settings

if settings.DEBUG and find_spec("silk"):
    urlpatterns += [
        path("silk/", include("silk.urls", namespace="silk")),
    ]