from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.RoleListCreateAPIView.as_view(),
        name="role-list-create",
    ),
    path(
        "<int:pk>/",
        views.RoleRetrieveUpdateDestroyAPIView.as_view(),
        name="role-detail",
    ),
]
