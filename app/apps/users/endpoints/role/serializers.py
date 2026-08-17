from rest_framework import serializers

from apps.users import models


class RoleListSerializer(serializers.ModelSerializer):
    active_users_count = serializers.IntegerField(read_only=True)
    actions_count = serializers.SerializerMethodField()

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
            "description",
            "color",
            "active_users_count",
            "actions_count",
            'actions',
        )

    def get_actions_count(self, obj) -> int:
        return len(obj.actions or [])


class RoleCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
            "description",
            "color",
            "actions",
        )


class RoleDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
            "description",
            "color",
            "actions",
        )


class RoleUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = models.Role
        fields = (
            "id",
            "name",
            "description",
            "color",
            "actions",
        )
        extra_kwargs = {
            "name": {"required": False},
        }
