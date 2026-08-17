from django.db import models

from apps.common.models import TimeStamp, DeleteMixin


class Pipeline(TimeStamp, DeleteMixin):
    name = models.CharField(
        max_length=255,
        verbose_name='Name',
    )
    author = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name='pipelines',
        null=True,
        blank=True,
        verbose_name='Author',
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name='Order',
    )

    class Meta:
        db_table = 'pipelines'
        ordering = ('order', 'id')
        verbose_name = 'Pipeline'
        verbose_name_plural = 'Pipelines'

    def __str__(self):
        return self.name
