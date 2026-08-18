from typing import Any

from utils.filters import filter_by_is_deleted, parse_bool_param
from utils.service_view import BaseService

from apps.users import models
from . import serializers


class EmployeeBaseService(BaseService):

    def get_queryset(self):
        queryset = models.User.objects.select_related("role")
        return filter_by_is_deleted(queryset, self.request.query_params)

    def get_object(self) -> models.User:
        pk = self.kwargs["pk"]
        obj = self.get_queryset().filter(pk=pk).first()
        if obj is None:
            raise self.error(f"id={pk} bo'yicha xodim topilmadi.")
        return obj


class EmployeeListService(EmployeeBaseService):
    return_result_directly = True

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params

        role = params.get("role")
        if role:
            queryset = queryset.filter(role_id=role)

        is_active = parse_bool_param(params, "is_active")
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active)

        search = params.get("search")
        if search:
            queryset = queryset.filter(full_name__icontains=search)

        return queryset.order_by("-id")

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.EmployeeSerializer(self.get_queryset(), many=True).data


class EmployeeDetailService(EmployeeBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.EmployeeSerializer(self.get_object()).data


class EmployeeCreateService(EmployeeBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        data = dict(serializer.validated_data)
        password = data.pop("password")
        employee = models.User.objects.create_user(password=password, **data)
        self.logger.info("Xodim yaratildi: id=%s, user=%s", employee.pk, self.user)
        return serializers.EmployeeSerializer(employee).data


class EmployeeUpdateService(EmployeeBaseService):
    return_result_directly = True

    def check_username(self, employee: models.User, username: str | None) -> None:
        if not username:
            return
        exists = (
            models.User.objects.filter(username=username)
            .exclude(pk=employee.pk)
            .exists()
        )
        if exists:
            raise self.error(f"`{username}` username allaqachon band.")

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        employee = self.get_object()
        data = dict(serializer.validated_data)
        password = data.pop("password", None)
        self.check_username(employee, data.get("username"))

        for field, value in data.items():
            setattr(employee, field, value)

        update_fields = list(data.keys())
        if password:
            employee.set_password(password)
            update_fields.append("password")

        if update_fields:
            employee.save(update_fields=[*update_fields, "updated_at"])
        self.logger.info("Xodim yangilandi: id=%s", employee.pk)
        return serializers.EmployeeSerializer(employee).data


class EmployeeDeleteService(EmployeeBaseService):

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        employee = self.get_object()
        if employee.pk == self.user.pk:
            raise self.error("O'zingizni o'chira olmaysiz.")
        employee.delete()
        self.logger.info("Xodim o'chirildi: id=%s", employee.pk)
