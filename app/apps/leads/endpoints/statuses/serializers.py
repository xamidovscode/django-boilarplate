from rest_framework import serializers

from apps.leads import models


class StatusSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.full_name", read_only=True)
    leads_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = models.Status
        fields = (
            "id",
            "pipeline",
            "name",
            "code",
            "color",
            "leads_count",
            "author",
            "author_name",
            "created_at",
            "updated_at",
        )


class StatusCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Status
        fields = (
            "pipeline",
            "name",
            "color",
        )
        extra_kwargs = {
            "color": {"required": False},
        }


class StatusUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Status
        fields = (
            "pipeline",
            "name",
            "color",
        )
        extra_kwargs = {
            "pipeline": {"required": False},
            "name": {"required": False},
            "color": {"required": False},
        }
