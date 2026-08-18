from django.db import models
from django.utils import timezone


class TimeStamp(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = models.Manager()

    class Meta:
        abstract = True


class DeleteMixin(models.Model):
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    objects = models.Manager()

    class Meta:
        abstract = True

    def delete(self, using=None, keep_parents=False):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=self.soft_delete_fields())

    def hard_delete(self):
        super().delete()

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save(update_fields=self.soft_delete_fields())

    def soft_delete_fields(self) -> list[str]:
        """Soft-delete/restore paytida saqlanadigan maydonlar; subclass kengaytiradi."""
        return ["is_deleted", "deleted_at"]


class PageSetting(models.Model):
    page = models.CharField(
        max_length=255,
        verbose_name='Page',
    )
    json = models.JSONField(
        default=dict,
        blank=True,
        verbose_name='Json',
    )
    author = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name='page_settings',
        null=True,
        blank=True,
        verbose_name='Author',
    )

    class Meta:
        db_table = 'page_settings'
        ordering = ('-id',)
        verbose_name = 'Page Setting'
        verbose_name_plural = 'Page Settings'
        constraints = (
            models.UniqueConstraint(
                fields=('page', 'author'),
                name='unique_page_author',
            ),
        )

    def __str__(self):
        return self.page
