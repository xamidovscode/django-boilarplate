from django.urls import path, include

urlpatterns = [
    path("pipelines/", include("apps.leads.endpoints.pipelines.urls")),
    path("statuses/", include("apps.leads.endpoints.statuses.urls")),
    path("", include("apps.leads.endpoints.common.urls")),
    path("", include("apps.leads.endpoints.leads.urls")),
]
