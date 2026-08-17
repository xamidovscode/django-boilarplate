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


class Status(TimeStamp, DeleteMixin):
    class Code(models.TextChoices):
        MANUAL = 'manual', 'Manual'
        PENDING = 'pending', 'Pending'
        SUCCESS = 'success', 'Success'
        LOOSED = 'loosed', 'Loosed'

    DEFAULTS = (
        (Code.PENDING, 'Yangi lidlar'),
        (Code.MANUAL, "Bog'lanildi"),
        (Code.SUCCESS, 'Muvaffaqiyatli yakunlangan'),
        (Code.LOOSED, 'Yoqotilgan'),
    )

    pipeline = models.ForeignKey(
        "leads.Pipeline",
        on_delete=models.CASCADE,
        related_name='statuses',
        verbose_name='Pipeline',
    )
    name = models.CharField(
        max_length=255,
        verbose_name='Name',
    )
    code = models.CharField(
        max_length=32,
        choices=Code.choices,
        default=Code.MANUAL,
        verbose_name='Code',
    )
    color = models.CharField(
        max_length=32,
        blank=True,
        default='',
        verbose_name='Color',
    )
    author = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name='statuses',
        null=True,
        blank=True,
        verbose_name='Author',
    )

    class Meta:
        db_table = 'statuses'
        ordering = ('id',)
        verbose_name = 'Status'
        verbose_name_plural = 'Statuses'

    def __str__(self):
        return self.name
