from rest_framework import serializers

from apps.leads import models


class PipelineSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.full_name", read_only=True)

    class Meta:
        model = models.Pipeline
        fields = (
            "id",
            "name",
            "author",
            "author_name",
            "order",
            "created_at",
            "updated_at",
        )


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
