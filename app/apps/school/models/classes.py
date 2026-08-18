from django.db import models

from apps.common.models import TimeStamp, DeleteMixin


class Class(TimeStamp, DeleteMixin):
    academic_year = models.ForeignKey(
        "school.AcademicYear",
        on_delete=models.CASCADE,
        related_name='classes',
        verbose_name='Academic Year',
    )
    class_type = models.ForeignKey(
        "school.ClassType",
        on_delete=models.PROTECT,
        related_name='classes',
        verbose_name='Class Type',
    )
    instruction_language = models.ForeignKey(
        "school.InstructionLanguage",
        on_delete=models.PROTECT,
        related_name='classes',
        verbose_name='Instruction Language',
    )
    shift = models.ForeignKey(
        "school.Shift",
        on_delete=models.PROTECT,
        related_name='classes',
        verbose_name='Shift',
    )
    teacher = models.ForeignKey(
        "users.User",
        on_delete=models.SET_NULL,
        related_name='supervised_classes',
        null=True,
        blank=True,
        verbose_name='Teacher',
    )
    name = models.CharField(
        max_length=255,
        verbose_name='Name',
    )

    class Meta:
        db_table = 'classes'
        ordering = ('name', 'id')
        verbose_name = 'Class'
        verbose_name_plural = 'Classes'

    def __str__(self):
        return self.name
