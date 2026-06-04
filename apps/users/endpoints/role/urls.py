from django.urls import path

from . import views

urlpatterns = [
    path(
        "roles/",
        views.RoleListCreateAPIView.as_view(),
        name="role-list-create",
    ),
    path(
        "roles/<int:pk>/",
        views.RoleRetrieveUpdateDestroyAPIView.as_view(),
        name="role-detail",
    ),
]
