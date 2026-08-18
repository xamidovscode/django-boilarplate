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
