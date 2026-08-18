from rest_framework import serializers

from apps.school import models


class AcademicYearSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.AcademicYear
        fields = (
            "id",
            "code",
            "from_date",
            "to_date",
            "current_year",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class AcademicYearCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.AcademicYear
        fields = (
            "code",
            "from_date",
            "to_date",
            "current_year",
        )
        extra_kwargs = {
            "current_year": {"required": False},
        }


class AcademicYearUpdateSerializer(AcademicYearCreateSerializer):

    class Meta(AcademicYearCreateSerializer.Meta):
        extra_kwargs = {
            "code": {"required": False},
            "from_date": {"required": False},
            "to_date": {"required": False},
            "current_year": {"required": False},
        }


class ShiftSerializer(serializers.ModelSerializer):
    academic_year_code = serializers.CharField(source="academic_year.code", read_only=True)

    class Meta:
        model = models.Shift
        fields = (
            "id",
            "academic_year",
            "academic_year_code",
            "name",
            "start_time",
            "end_time",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class ShiftCreateSerializer(serializers.ModelSerializer):
    academic_year = serializers.PrimaryKeyRelatedField(
        queryset=models.AcademicYear.objects.filter(is_deleted=False),
    )

    class Meta:
        model = models.Shift
        fields = (
            "academic_year",
            "name",
            "start_time",
            "end_time",
        )


class ShiftUpdateSerializer(ShiftCreateSerializer):
    academic_year = serializers.PrimaryKeyRelatedField(
        queryset=models.AcademicYear.objects.filter(is_deleted=False),
        required=False,
    )

    class Meta(ShiftCreateSerializer.Meta):
        extra_kwargs = {
            "name": {"required": False},
            "start_time": {"required": False},
            "end_time": {"required": False},
        }


class ClassTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.ClassType
        fields = (
            "id",
            "name",
            "description",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class ClassTypeCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.ClassType
        fields = (
            "name",
            "description",
        )
        extra_kwargs = {
            "description": {"required": False},
        }


class ClassTypeUpdateSerializer(ClassTypeCreateSerializer):

    class Meta(ClassTypeCreateSerializer.Meta):
        extra_kwargs = {
            "name": {"required": False},
            "description": {"required": False},
        }


class InstructionLanguageSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.InstructionLanguage
        fields = (
            "id",
            "name",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class InstructionLanguageCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.InstructionLanguage
        fields = (
            "name",
        )


class InstructionLanguageUpdateSerializer(InstructionLanguageCreateSerializer):

    class Meta(InstructionLanguageCreateSerializer.Meta):
        extra_kwargs = {
            "name": {"required": False},
        }
