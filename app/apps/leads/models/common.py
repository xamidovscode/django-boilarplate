from django.db import models

from apps.common.models import TimeStamp, DeleteMixin


class ExtraContact(TimeStamp, DeleteMixin):
    class Type(models.TextChoices):
        PHONE = 'phone', 'Phone'
        EMAIL = 'email', 'Email'
        TELEGRAM = 'telegram', 'Telegram'
        INSTAGRAM = 'instagram', 'Instagram'
        OTHER = 'other', 'Other'

    lead = models.ForeignKey(
        "leads.Lead",
        on_delete=models.CASCADE,
        related_name='extra_contacts',
        verbose_name='Lead',
    )
    type = models.CharField(
        max_length=32,
        choices=Type.choices,
        default=Type.PHONE,
        verbose_name='Type',
    )
    value = models.CharField(
        max_length=255,
        verbose_name='Value',
    )
    full_name = models.CharField(
        max_length=255,
        blank=True,
        default='',
        verbose_name='Full Name',
    )
    comment = models.TextField(
        blank=True,
        default='',
        verbose_name='Comment',
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name='Order',
    )

    class Meta:
        db_table = 'extra_contacts'
        ordering = ('order', 'id')
        verbose_name = 'Extra Contact'
        verbose_name_plural = 'Extra Contacts'

    def __str__(self):
        return f'{self.get_type_display()}: {self.value}'


class Comment(TimeStamp, DeleteMixin):
    lead = models.ForeignKey(
        "leads.Lead",
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='Lead',
    )
    text = models.TextField(
        verbose_name='Text',
    )
    author = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name='lead_comments',
        null=True,
        blank=True,
        verbose_name='Author',
    )

    class Meta:
        db_table = 'lead_comments'
        ordering = ('-id',)
        verbose_name = 'Lead Comment'
        verbose_name_plural = 'Lead Comments'

    def __str__(self):
        return f'{self.lead_id}: {self.text[:50]}'
