from django.urls import path, include

urlpatterns = [
    path("users/", include("apps.users.endpoints.urls")),
    path("common/", include("apps.common.endpoints.urls")),
    path("leads/", include("apps.leads.endpoints.urls")),
    path("school/", include("apps.school.endpoints.urls")),
    path("ai-agent/", include("apps.ai_agent.endpoints.urls")),
]