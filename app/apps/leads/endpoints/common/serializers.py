from rest_framework import serializers

from apps.leads import models


class CommentSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.full_name", read_only=True)

    class Meta:
        model = models.Comment
        fields = (
            "id",
            "lead",
            "text",
            "author",
            "author_name",
            "is_deleted",
            "created_at",
            "updated_at",
        )


class CommentCreateSerializer(serializers.ModelSerializer):
    lead = serializers.PrimaryKeyRelatedField(
        queryset=models.Lead.objects.filter(is_deleted=False),
    )

    class Meta:
        model = models.Comment
        fields = (
            "lead",
            "text",
        )


class CommentUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Comment
        fields = (
            "text",
        )
        extra_kwargs = {
            "text": {"required": False},
        }
