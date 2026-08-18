from django.urls import path

from . import views

urlpatterns = [
    path(
        "classes/",
        views.ClassListAPIView.as_view(),
        name="class-list",
    ),
    path(
        "classes/create/",
        views.ClassCreateAPIView.as_view(),
        name="class-create",
    ),
    path(
        "classes/<int:pk>/detail/",
        views.ClassDetailAPIView.as_view(),
        name="class-detail",
    ),
    path(
        "classes/<int:pk>/",
        views.ClassUpdateAPIView.as_view(),
        name="class-update",
    ),
    path(
        "classes/<int:pk>/delete/",
        views.ClassDeleteAPIView.as_view(),
        name="class-delete",
    ),
]
