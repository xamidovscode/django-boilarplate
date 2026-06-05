from importlib.util import find_spec

from django.conf import settings
from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include
from drf_spectacular.views import SpectacularSwaggerView, SpectacularAPIView

urlpatterns = [
    # Konteyner/balanslagich uchun yengil healthcheck (autentifikatsiyasiz).
    path("health/", lambda request: JsonResponse({"status": "ok"}), name="health"),
    path('admin/', admin.site.urls),
    path('api/v1/', include('apps.api_v1')),
    path("schema/", SpectacularAPIView.as_view(), name="api-schema"),
    path("docs/", SpectacularSwaggerView.as_view(url_name="api-schema")),
]

# django-silk faqat dev rejimda (DEBUG=True va silk o'rnatilgan bo'lsa).
if settings.DEBUG and find_spec("silk"):
    urlpatterns += [
        path("silk/", include("silk.urls", namespace="silk")),
    ]
