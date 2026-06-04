__all__ = (
    'User',
)

from django.contrib.auth.models import AbstractUser
from django.db import models
from rest_framework_simplejwt.tokens import RefreshToken

from apps.common.models import TimeStamp, DeleteMixin
from apps.users.managers import UserManager


class User(AbstractUser, TimeStamp, DeleteMixin):
    first_name = None
    last_name = None
    email = None
    groups = None
    user_permissions = None

    full_name = models.CharField(
        max_length=255, verbose_name='Full Name'
    )
    phone = models.CharField(
        max_length=255, verbose_name='Phone Number'
    )
    role = models.ForeignKey(
        "users.Role",
        on_delete=models.PROTECT,
        verbose_name='Role',
        related_name='users',
        null=True,
        blank=True,
    )
    actions = models.JSONField(
        default=list,
        blank=True,
        verbose_name='Actions',
    )

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def get_tokens_for_user(self):
        refresh = RefreshToken.for_user(self)

        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }

    @property
    def all_actions(self) -> list:
        """Effective actions: role actions merged with user-specific actions."""
        role_actions = self.role.actions if self.role else []
        return list(dict.fromkeys([*role_actions, *self.actions]))

    def __str__(self):
        return self.username
