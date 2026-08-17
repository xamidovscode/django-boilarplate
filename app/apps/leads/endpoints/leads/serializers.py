from rest_framework import serializers

from apps.leads import models
from apps.users import models as user_models


class LeadSerializer(serializers.ModelSerializer):
    pipeline_name = serializers.CharField(source="pipeline.name", read_only=True)
    status_name = serializers.CharField(source="status.name", read_only=True)
    status_color = serializers.CharField(source="status.color", read_only=True)
    responsible_name = serializers.CharField(source="responsible.full_name", read_only=True)
    author_name = serializers.CharField(source="author.full_name", read_only=True)

    class Meta:
        model = models.Lead
        fields = (
            "id",
            "pipeline",
            "pipeline_name",
            "status",
            "status_name",
            "status_color",
            "full_name",
            "phone",
            "email",
            "source",
            "budget",
            "comment",
            "responsible",
            "responsible_name",
            "author",
            "author_name",
            "order",
            "created_at",
            "updated_at",
        )


class LeadUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = user_models.User
        fields = (
            "id",
            "username",
            "full_name",
            "phone",
            "is_active",
        )


class LeadPipelineSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Pipeline
        fields = (
            "id",
            "name",
            "order",
        )


class LeadStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Status
        fields = (
            "id",
            "name",
            "code",
            "color",
        )


class LeadDetailSerializer(serializers.ModelSerializer):
    pipeline = LeadPipelineSerializer(read_only=True)
    status = LeadStatusSerializer(read_only=True)
    responsible = LeadUserSerializer(read_only=True)
    author = LeadUserSerializer(read_only=True)

    class Meta:
        model = models.Lead
        fields = (
            "id",
            "pipeline",
            "status",
            "full_name",
            "phone",
            "email",
            "source",
            "budget",
            "comment",
            "responsible",
            "author",
            "order",
            "created_at",
            "updated_at",
        )


class LeadCreateSerializer(serializers.ModelSerializer):
    pipeline = serializers.PrimaryKeyRelatedField(
        queryset=models.Pipeline.objects.filter(is_deleted=False),
    )
    status = serializers.PrimaryKeyRelatedField(
        queryset=models.Status.objects.filter(is_deleted=False),
        required=False,
        allow_null=True,
    )
    responsible = serializers.PrimaryKeyRelatedField(
        queryset=user_models.User.objects.filter(is_deleted=False),
        required=False,
        allow_null=True,
    )

    class Meta:
        model = models.Lead
        fields = (
            "pipeline",
            "status",
            "full_name",
            "phone",
            "email",
            "source",
            "budget",
            "comment",
            "responsible",
            "order",
        )
        extra_kwargs = {
            "email": {"required": False},
            "source": {"required": False},
            "budget": {"required": False},
            "comment": {"required": False},
            "order": {"required": False},
        }


class LeadUpdateSerializer(serializers.ModelSerializer):
    pipeline = serializers.PrimaryKeyRelatedField(
        queryset=models.Pipeline.objects.filter(is_deleted=False),
        required=False,
    )
    status = serializers.PrimaryKeyRelatedField(
        queryset=models.Status.objects.filter(is_deleted=False),
        required=False,
    )
    responsible = serializers.PrimaryKeyRelatedField(
        queryset=user_models.User.objects.filter(is_deleted=False),
        required=False,
        allow_null=True,
    )

    class Meta:
        model = models.Lead
        fields = (
            "pipeline",
            "status",
            "full_name",
            "phone",
            "email",
            "source",
            "budget",
            "comment",
            "responsible",
            "order",
        )
        extra_kwargs = {
            "full_name": {"required": False},
            "phone": {"required": False},
            "email": {"required": False},
            "source": {"required": False},
            "budget": {"required": False},
            "comment": {"required": False},
            "order": {"required": False},
        }
