from django.urls import path, include

from . import views

urlpatterns = [
    path(
        "page-settings/",
        include("apps.common.endpoints.page_settings.urls"),
    ),
    path(
        "",
        views.ExampleListAPIView.as_view(),
        name="example-list",
    ),
    path(
        "create/",
        views.ExampleCreateAPIView.as_view(),
        name="example-create",
    ),
    path(
        "<int:pk>/",
        views.ExampleUpdateAPIView.as_view(),
        name="example-update",
    ),
    path(
        "<int:pk>/delete/",
        views.ExampleDeleteAPIView.as_view(),
        name="example-delete",
    ),
]
