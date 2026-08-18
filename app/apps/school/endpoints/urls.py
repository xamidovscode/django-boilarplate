from django.urls import path, include

urlpatterns = [
    path("", include("apps.school.endpoints.common.urls")),
    path("", include("apps.school.endpoints.classes.urls")),
]
