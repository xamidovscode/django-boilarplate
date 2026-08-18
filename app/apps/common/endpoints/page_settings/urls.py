from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.PageSettingListAPIView.as_view(),
        name="page-setting-list",
    ),
    path(
        "save/",
        views.PageSettingSaveAPIView.as_view(),
        name="page-setting-save",
    ),
]
