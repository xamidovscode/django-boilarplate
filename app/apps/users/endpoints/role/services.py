from typing import Any

from django.db.models import Count, ProtectedError, Q

from utils.service_view import BaseService

from apps.users import models
from . import serializers


class RoleBaseService(BaseService):

    def get_queryset(self):
        return models.Role.objects.all()

    def get_object(self) -> models.Role:
        pk = self.kwargs["pk"]
        obj = self.get_queryset().filter(pk=pk).first()
        if obj is None:
            raise self.error(f"id={pk} bo'yicha rol topilmadi.")
        return obj


class RoleListService(RoleBaseService):
    return_result_directly = True

    def get_queryset(self):
        # Bu filtr - hisob-kitob sharti ("nechta faol xodim"), ro'yxat filtri emas.
        return (
            super()
            .get_queryset()
            .annotate(
                active_users_count=Count(
                    "users",
                    filter=Q(users__is_active=True, users__is_deleted=False),
                    distinct=True,
                )
            )
            .order_by("-id")
        )

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.RoleListSerializer(self.get_queryset(), many=True).data


class RoleCreateService(RoleBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        role = models.Role.objects.create(**serializer.validated_data)
        self.logger.info("Rol yaratildi: id=%s, user=%s", role.pk, self.user)
        return serializers.RoleDetailSerializer(role).data


class RoleUpdateService(RoleBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        role = self.get_object()
        data = serializer.validated_data
        for field, value in data.items():
            setattr(role, field, value)
        if data:
            role.save(update_fields=[*data.keys(), "updated_at"])
        self.logger.info("Rol yangilandi: id=%s", role.pk)
        return serializers.RoleDetailSerializer(role).data


class RoleDeleteService(RoleBaseService):

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        role = self.get_object()
        try:
            role.delete()
        except ProtectedError:
            raise self.error(
                f"id={role.pk} rol foydalanuvchilarga biriktirilgan, "
                f"avval ularni boshqa rolga o'tkazing."
            )
        self.logger.info("Rol o'chirildi: id=%s", role.pk)
