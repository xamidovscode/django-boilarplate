from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.PipelineListAPIView.as_view(),
        name="pipeline-list",
    ),
    path(
        "create/",
        views.PipelineCreateAPIView.as_view(),
        name="pipeline-create",
    ),
    path(
        "<int:pk>/detail/",
        views.PipelineDetailAPIView.as_view(),
        name="pipeline-detail",
    ),
    path(
        "<int:pk>/",
        views.PipelineUpdateAPIView.as_view(),
        name="pipeline-update",
    ),
    path(
        "<int:pk>/delete/",
        views.PipelineDeleteAPIView.as_view(),
        name="pipeline-delete",
    ),
]
