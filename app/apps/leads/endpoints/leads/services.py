from typing import Any

from utils.filters import filter_by_is_deleted
from utils.service_view import BaseService

from apps.leads import models
from . import serializers


class LeadBaseService(BaseService):

    def get_queryset(self):
        queryset = models.Lead.objects.select_related(
            "pipeline", "status", "responsible", "author"
        ).prefetch_related("extra_contacts")
        return filter_by_is_deleted(queryset, self.request.query_params)

    def get_object(self) -> models.Lead:
        pk = self.kwargs["pk"]
        obj = self.get_queryset().filter(pk=pk).first()
        if obj is None:
            raise self.error(f"id={pk} bo'yicha lid topilmadi.")
        return obj

    def check_status_pipeline(self, pipeline: models.Pipeline, status: models.Status) -> None:
        """Status tanlangan pipeline'ga tegishli bo'lishi shart."""
        if status.pipeline_id != pipeline.pk:
            raise self.error(
                f"id={status.pk} status id={pipeline.pk} pipeline'ga tegishli emas."
            )

    def save_extra_contacts(self, lead: models.Lead, items: list[dict]) -> None:
        """`id` bo'lsa — tahrirlaymiz, bo'lmasa — yangi kontakt qo'shamiz.

        Ro'yxatga kirmagan kontaktlarga tegilmaydi; o'chirish/tiklash
        elementdagi `is_deleted` orqali boshqariladi.
        """
        for item in items:
            data = dict(item)
            pk = data.pop("id", None)
            is_deleted = data.pop("is_deleted", None)

            if pk is None:
                models.ExtraContact.objects.create(lead=lead, **data)
                continue

            contact = lead.extra_contacts.filter(pk=pk).first()
            if contact is None:
                raise self.error(
                    f"id={pk} qo'shimcha kontakt id={lead.pk} lidga tegishli emas."
                )

            if data:
                for field, value in data.items():
                    setattr(contact, field, value)
                contact.save(update_fields=[*data.keys(), "updated_at"])

            if is_deleted is True and not contact.is_deleted:
                contact.delete()
            elif is_deleted is False and contact.is_deleted:
                contact.restore()

        # Prefetch keshi eskirdi — javobda yangi kontaktlar ko'rinishi uchun tozalaymiz.
        lead.refresh_from_db()


class LeadListService(LeadBaseService):
    return_result_directly = True

    FILTER_FIELDS = ("pipeline", "status", "responsible", "source")

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params

        for field in self.FILTER_FIELDS:
            value = params.get(field)
            if value:
                queryset = queryset.filter(**{field: value})

        search = params.get("search")
        if search:
            queryset = queryset.filter(full_name__icontains=search)

        return queryset

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.LeadSerializer(self.get_queryset(), many=True).data


class LeadDetailService(LeadBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return serializers.LeadDetailSerializer(self.get_object()).data


class LeadCreateService(LeadBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        data = dict(serializer.validated_data)
        extra_contacts = data.pop("extra_contacts", [])
        pipeline = data.pop("pipeline")
        status = data.pop("status", None) or self.get_default_status(pipeline)
        self.check_status_pipeline(pipeline, status)

        lead = models.Lead.objects.create(
            pipeline=pipeline,
            status=status,
            author=self.user,
            **data,
        )
        if extra_contacts:
            self.save_extra_contacts(lead, extra_contacts)
        self.logger.info("Lid yaratildi: id=%s, user=%s", lead.pk, self.user)
        return serializers.LeadDetailSerializer(lead).data

    def get_default_status(self, pipeline: models.Pipeline) -> models.Status:
        # Yozish yo'li: o'chirilgan statusni default qilib bermaymiz.
        status = (
            models.Status.objects.filter(
                pipeline=pipeline,
                code=models.Status.Code.PENDING,
                is_deleted=False,
            )
            .order_by("id")
            .first()
        )
        if status is None:
            raise self.error(
                f"id={pipeline.pk} pipeline'da `pending` status yo'q, `status` ni ko'rsating."
            )
        return status


class LeadUpdateService(LeadBaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        lead = self.get_object()
        data = dict(serializer.validated_data)
        extra_contacts = data.pop("extra_contacts", None)
        if "pipeline" in data or "status" in data:
            self.check_status_pipeline(
                data.get("pipeline", lead.pipeline),
                data.get("status", lead.status),
            )

        for field, value in data.items():
            setattr(lead, field, value)
        if data:
            lead.save(update_fields=[*data.keys(), "updated_at"])
        if extra_contacts:
            self.save_extra_contacts(lead, extra_contacts)
        self.logger.info("Lid yangilandi: id=%s", lead.pk)
        return serializers.LeadDetailSerializer(lead).data


class LeadDeleteService(LeadBaseService):

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        lead = self.get_object()
        lead.delete()
        self.logger.info("Lid o'chirildi: id=%s", lead.pk)
