from django.urls import path, include

urlpatterns = [
    path("", include("apps.users.endpoints.urls")),
    path("", include("apps.common.endpoints.urls")),
    path("", include("apps.leads.endpoints.urls")),
]