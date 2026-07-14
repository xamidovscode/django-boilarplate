from django.urls import path, include

urlpatterns = [
    path("auth/", include("apps.users.endpoints.auth.urls")),
    path("users/", include("apps.users.endpoints.users.urls")),
    path("roles/", include("apps.users.endpoints.role.urls")),
]
