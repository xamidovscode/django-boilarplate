from rest_framework import serializers

from apps.leads import models
from apps.users import models as user_models


class LeadExtraContactSerializer(serializers.ModelSerializer):
    """Lidning qo'shimcha kontaktlari — o'qish uchun."""

    class Meta:
        model = models.ExtraContact
        fields = (
            "id",
            "type",
            "value",
            "full_name",
            "comment",
            "order",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class LeadExtraContactWriteSerializer(serializers.ModelSerializer):
    """`id` bilan — mavjudini tahrirlash, `id`siz — yangi kontakt qo'shish."""

    id = serializers.IntegerField(required=False)
    is_deleted = serializers.BooleanField(required=False)

    class Meta:
        model = models.ExtraContact
        fields = (
            "id",
            "type",
            "value",
            "full_name",
            "comment",
            "order",
            "is_deleted",
        )
        extra_kwargs = {
            "type": {"required": False},
            "value": {"required": False},
            "full_name": {"required": False},
            "comment": {"required": False},
            "order": {"required": False},
        }

    def validate(self, attrs):
        if attrs.get("id") is None and not attrs.get("value"):
            raise serializers.ValidationError(
                {"value": "Yangi kontakt uchun `value` majburiy."}
            )
        return attrs


class LeadSerializer(serializers.ModelSerializer):
    pipeline_name = serializers.CharField(source="pipeline.name", read_only=True)
    status_name = serializers.CharField(source="status.name", read_only=True)
    status_color = serializers.CharField(source="status.color", read_only=True)
    responsible_name = serializers.CharField(source="responsible.full_name", read_only=True)
    author_name = serializers.CharField(source="author.full_name", read_only=True)
    extra_contacts = LeadExtraContactSerializer(many=True, read_only=True)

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
            "extra_contacts",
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
    extra_contacts = LeadExtraContactSerializer(many=True, read_only=True)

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
            "extra_contacts",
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
    extra_contacts = LeadExtraContactWriteSerializer(many=True, required=False)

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
            "extra_contacts",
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
    extra_contacts = LeadExtraContactWriteSerializer(many=True, required=False)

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
            "extra_contacts",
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
