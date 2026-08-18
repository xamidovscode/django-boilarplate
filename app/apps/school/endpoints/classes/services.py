from apps.school import models
from apps.school.endpoints.base import (
    CreateServiceMixin,
    DeleteServiceMixin,
    DetailServiceMixin,
    ListServiceMixin,
    SchoolBaseService,
    UpdateServiceMixin,
)
from . import serializers


class ClassBaseService(SchoolBaseService):
    model = models.Class
    serializer_class = serializers.ClassSerializer
    select_related = (
        "academic_year",
        "class_type",
        "instruction_language",
        "shift",
        "teacher",
    )
    object_name = "sinf"


class ClassListService(ListServiceMixin, ClassBaseService):
    FILTER_FIELDS = (
        "academic_year",
        "class_type",
        "instruction_language",
        "shift",
        "teacher",
    )

    def get_queryset(self):
        queryset = super().get_queryset()
        params = self.request.query_params

        for field in self.FILTER_FIELDS:
            value = params.get(field)
            if value:
                queryset = queryset.filter(**{f"{field}_id": value})

        search = params.get("search")
        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset


class ClassDetailService(DetailServiceMixin, ClassBaseService):
    pass


class ClassCreateService(CreateServiceMixin, ClassBaseService):
    pass


class ClassUpdateService(UpdateServiceMixin, ClassBaseService):
    pass


class ClassDeleteService(DeleteServiceMixin, ClassBaseService):
    pass
