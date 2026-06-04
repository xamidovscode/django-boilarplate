from django.urls import path, include

urlpatterns = [
    path("", include("apps.users.endpoints.auth.urls")),
    path("", include("apps.users.endpoints.users.urls")),
    path("", include("apps.users.endpoints.role.urls")),
]
