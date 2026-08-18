from django.db import models

from apps.common.models import TimeStamp, DeleteMixin


class Lead(TimeStamp, DeleteMixin):
    class Source(models.TextChoices):
        MANUAL = 'manual', 'Manual'
        PHONE = 'phone', 'Phone'
        TELEGRAM = 'telegram', 'Telegram'
        INSTAGRAM = 'instagram', 'Instagram'
        WEBSITE = 'website', 'Website'
        OTHER = 'other', 'Other'

    pipeline = models.ForeignKey(
        "leads.Pipeline",
        on_delete=models.CASCADE,
        related_name='leads',
        verbose_name='Pipeline',
    )
    status = models.ForeignKey(
        "leads.Status",
        on_delete=models.PROTECT,
        related_name='leads',
        verbose_name='Status',
    )
    full_name = models.CharField(
        max_length=255,
        verbose_name='Full Name',
    )
    phone = models.CharField(
        max_length=255,
        verbose_name='Phone Number',
    )
    email = models.EmailField(
        blank=True,
        default='',
        verbose_name='Email',
    )
    source = models.CharField(
        max_length=32,
        choices=Source.choices,
        default=Source.MANUAL,
        verbose_name='Source',
    )
    budget = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Budget',
    )
    comment = models.TextField(
        blank=True,
        default='',
        verbose_name='Comment',
    )
    responsible = models.ForeignKey(
        "users.User",
        on_delete=models.SET_NULL,
        related_name='responsible_leads',
        null=True,
        blank=True,
        verbose_name='Responsible',
    )
    author = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name='leads',
        null=True,
        blank=True,
        verbose_name='Author',
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name='Order',
    )

    class Meta:
        db_table = 'leads'
        ordering = ('order', '-id')
        verbose_name = 'Lead'
        verbose_name_plural = 'Leads'

    def __str__(self):
        return self.full_name
