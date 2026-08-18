from rest_framework import serializers

from apps.school import models
from apps.users import models as user_models


class ClassSerializer(serializers.ModelSerializer):
    academic_year_code = serializers.CharField(source="academic_year.code", read_only=True)
    class_type_name = serializers.CharField(source="class_type.name", read_only=True)
    instruction_language_name = serializers.CharField(
        source="instruction_language.name", read_only=True
    )
    shift_name = serializers.CharField(source="shift.name", read_only=True)
    teacher_name = serializers.CharField(source="teacher.full_name", read_only=True)

    class Meta:
        model = models.Class
        fields = (
            "id",
            "name",
            "academic_year",
            "academic_year_code",
            "class_type",
            "class_type_name",
            "instruction_language",
            "instruction_language_name",
            "shift",
            "shift_name",
            "teacher",
            "teacher_name",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class ClassCreateSerializer(serializers.ModelSerializer):
    academic_year = serializers.PrimaryKeyRelatedField(
        queryset=models.AcademicYear.objects.filter(is_deleted=False),
    )
    class_type = serializers.PrimaryKeyRelatedField(
        queryset=models.ClassType.objects.filter(is_deleted=False),
    )
    instruction_language = serializers.PrimaryKeyRelatedField(
        queryset=models.InstructionLanguage.objects.filter(is_deleted=False),
    )
    shift = serializers.PrimaryKeyRelatedField(
        queryset=models.Shift.objects.filter(is_deleted=False),
    )
    teacher = serializers.PrimaryKeyRelatedField(
        queryset=user_models.User.objects.filter(is_deleted=False),
        required=False,
        allow_null=True,
    )

    class Meta:
        model = models.Class
        fields = (
            "name",
            "academic_year",
            "class_type",
            "instruction_language",
            "shift",
            "teacher",
        )


class ClassUpdateSerializer(ClassCreateSerializer):
    academic_year = serializers.PrimaryKeyRelatedField(
        queryset=models.AcademicYear.objects.filter(is_deleted=False),
        required=False,
    )
    class_type = serializers.PrimaryKeyRelatedField(
        queryset=models.ClassType.objects.filter(is_deleted=False),
        required=False,
    )
    instruction_language = serializers.PrimaryKeyRelatedField(
        queryset=models.InstructionLanguage.objects.filter(is_deleted=False),
        required=False,
    )
    shift = serializers.PrimaryKeyRelatedField(
        queryset=models.Shift.objects.filter(is_deleted=False),
        required=False,
    )

    class Meta(ClassCreateSerializer.Meta):
        extra_kwargs = {
            "name": {"required": False},
        }
