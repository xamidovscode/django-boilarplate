from django.urls import path, include

urlpatterns = [
    path("test/", include("apps.ai_agent.endpoints.test.urls")),
]
