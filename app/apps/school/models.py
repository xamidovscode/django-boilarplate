from django.db import models

from apps.common.models import TimeStamp, DeleteMixin


class AcademicYear(TimeStamp, DeleteMixin):
    code = models.CharField(
        max_length=255,
        verbose_name='Code',
    )
    from_date = models.DateField(
        verbose_name='From Date',
    )
    to_date = models.DateField(
        verbose_name='To Date',
    )
    current_year = models.BooleanField(
        default=False,
        verbose_name='Current Year',
    )

    class Meta:
        db_table = 'academic_years'
        ordering = ('-from_date', '-id')
        verbose_name = 'Academic Year'
        verbose_name_plural = 'Academic Years'

    def __str__(self):
        return self.code


class Shift(TimeStamp, DeleteMixin):
    academic_year = models.ForeignKey(
        "school.AcademicYear",
        on_delete=models.CASCADE,
        related_name='shifts',
        verbose_name='Academic Year',
    )
    name = models.CharField(
        max_length=255,
        verbose_name='Name',
    )
    start_time = models.TimeField(
        verbose_name='Start Time',
    )
    end_time = models.TimeField(
        verbose_name='End Time',
    )

    class Meta:
        db_table = 'shifts'
        ordering = ('start_time', 'id')
        verbose_name = 'Shift'
        verbose_name_plural = 'Shifts'

    def __str__(self):
        return self.name


class ClassType(TimeStamp, DeleteMixin):
    name = models.CharField(
        max_length=255,
        verbose_name='Name',
    )
    description = models.TextField(
        blank=True,
        default='',
        verbose_name='Description',
    )

    class Meta:
        db_table = 'class_types'
        ordering = ('id',)
        verbose_name = 'Class Type'
        verbose_name_plural = 'Class Types'

    def __str__(self):
        return self.name


class InstructionLanguage(TimeStamp, DeleteMixin):
    name = models.CharField(
        max_length=255,
        verbose_name='Name',
    )

    class Meta:
        db_table = 'instruction_languages'
        ordering = ('id',)
        verbose_name = 'Instruction Language'
        verbose_name_plural = 'Instruction Languages'

    def __str__(self):
        return self.name
