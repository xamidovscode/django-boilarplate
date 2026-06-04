__all__ = (
    "Role",
)
from django.db import models

from apps.common.models import TimeStamp


class Role(TimeStamp):
    name = models.CharField(
        verbose_name='Name',
    )
    actions = models.JSONField(
        default=list,
        blank=True,
        verbose_name='Actions',
    )

    class Meta:
        db_table = 'roles'

    def __str__(self):
        return self.name
