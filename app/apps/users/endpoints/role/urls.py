from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.RoleListAPIView.as_view(),
        name="role-list",
    ),
    path(
        "create/",
        views.RoleCreateAPIView.as_view(),
        name="role-create",
    ),
    path(
        "<int:pk>/",
        views.RoleUpdateAPIView.as_view(),
        name="role-update",
    ),
    path(
        "<int:pk>/delete/",
        views.RoleDeleteAPIView.as_view(),
        name="role-delete",
    ),
]
