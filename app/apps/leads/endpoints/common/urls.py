from django.urls import path

from . import views

urlpatterns = [
    path(
        "comments/",
        views.CommentListAPIView.as_view(),
        name="lead-comment-list",
    ),
    path(
        "comments/create/",
        views.CommentCreateAPIView.as_view(),
        name="lead-comment-create",
    ),
    path(
        "comments/<int:pk>/detail/",
        views.CommentDetailAPIView.as_view(),
        name="lead-comment-detail",
    ),
    path(
        "comments/<int:pk>/",
        views.CommentUpdateAPIView.as_view(),
        name="lead-comment-update",
    ),
    path(
        "comments/<int:pk>/delete/",
        views.CommentDeleteAPIView.as_view(),
        name="lead-comment-delete",
    ),
]
