from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.StatusListAPIView.as_view(),
        name="status-list",
    ),
    path(
        "create/",
        views.StatusCreateAPIView.as_view(),
        name="status-create",
    ),
    path(
        "<int:pk>/",
        views.StatusUpdateAPIView.as_view(),
        name="status-update",
    ),
    path(
        "<int:pk>/delete/",
        views.StatusDeleteAPIView.as_view(),
        name="status-delete",
    ),
]
