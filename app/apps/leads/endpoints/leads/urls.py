from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.LeadListAPIView.as_view(),
        name="lead-list",
    ),
    path(
        "create/",
        views.LeadCreateAPIView.as_view(),
        name="lead-create",
    ),
    path(
        "<int:pk>/detail/",
        views.LeadDetailAPIView.as_view(),
        name="lead-detail",
    ),
    path(
        "<int:pk>/",
        views.LeadUpdateAPIView.as_view(),
        name="lead-update",
    ),
    path(
        "<int:pk>/delete/",
        views.LeadDeleteAPIView.as_view(),
        name="lead-delete",
    ),
]
