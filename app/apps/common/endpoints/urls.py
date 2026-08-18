from django.urls import path, include

urlpatterns = [
    path("page-settings/", include("apps.common.endpoints.page_settings.urls")),
    path("", include("apps.common.endpoints.api_examples.urls")),
]
