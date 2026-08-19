from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.TestAPIView.as_view(),
        name="ai-agent-test",
    ),
]
