from django.urls import path, include

urlpatterns = [
    path("auth/", include("apps.users.endpoints.auth.urls")),
    path("roles/", include("apps.users.endpoints.role.urls")),
    path("employees/", include("apps.users.endpoints.employee.urls")),
]
