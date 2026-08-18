from rest_framework import serializers

from apps.leads import models
from apps.users import models as user_models


class PipelineSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.full_name", read_only=True)
    statuses_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = models.Pipeline
        fields = (
            "id",
            "name",
            "author",
            "author_name",
            "statuses_count",
            "order",
            "created_at",
            "updated_at",
        )


class PipelineAuthorRoleSerializer(serializers.ModelSerializer):

    class Meta:
        model = user_models.Role
        fields = (
            "id",
            "name",
            "color",
        )


class PipelineAuthorSerializer(serializers.ModelSerializer):
    role = PipelineAuthorRoleSerializer(read_only=True)

    class Meta:
        model = user_models.User
        fields = (
            "id",
            "username",
            "full_name",
            "phone",
            "is_active",
            "role",
            "date_joined",
        )


class PipelineStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Status
        fields = (
            "id",
            "name",
            "code",
            "color",
            "created_at",
            "updated_at",
        )


class PipelineDetailSerializer(serializers.ModelSerializer):
    author = PipelineAuthorSerializer(read_only=True)
    statuses = PipelineStatusSerializer(many=True, read_only=True)
    statuses_count = serializers.SerializerMethodField()

    class Meta:
        model = models.Pipeline
        fields = (
            "id",
            "name",
            "order",
            "author",
            "statuses",
            "statuses_count",
            "created_at",
            "updated_at",
        )

    def get_statuses_count(self, obj) -> int:
        return len(obj.statuses.all())


class PipelineCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Pipeline
        fields = (
            "name",
            "order",
        )


class PipelineUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Pipeline
        fields = (
            "name",
            "order",
        )
        extra_kwargs = {
            "name": {"required": False},
            "order": {"required": False},
        }
