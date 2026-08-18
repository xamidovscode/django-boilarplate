from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.EmployeeListAPIView.as_view(),
        name="employee-list",
    ),
    path(
        "create/",
        views.EmployeeCreateAPIView.as_view(),
        name="employee-create",
    ),
    path(
        "<int:pk>/detail/",
        views.EmployeeDetailAPIView.as_view(),
        name="employee-detail",
    ),
    path(
        "<int:pk>/",
        views.EmployeeUpdateAPIView.as_view(),
        name="employee-update",
    ),
    path(
        "<int:pk>/delete/",
        views.EmployeeDeleteAPIView.as_view(),
        name="employee-delete",
    ),
]
