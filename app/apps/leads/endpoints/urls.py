from django.urls import path

from . import views

urlpatterns = [
    path(
        "pipelines/",
        views.PipelineListAPIView.as_view(),
        name="pipeline-list",
    ),
    path(
        "pipelines/create/",
        views.PipelineCreateAPIView.as_view(),
        name="pipeline-create",
    ),
    path(
        "pipelines/<int:pk>/",
        views.PipelineUpdateAPIView.as_view(),
        name="pipeline-update",
    ),
    path(
        "pipelines/<int:pk>/delete/",
        views.PipelineDeleteAPIView.as_view(),
        name="pipeline-delete",
    ),
]
