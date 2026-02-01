from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class WorkloadType(models.Model):
    """
    Тип нагрузки (лекции, практики, лабораторные и т.д.)
    """
    name = models.CharField(
        max_length=200,
        unique=True,
        verbose_name='Название'
    )
    short_name = models.CharField(
        max_length=50,
        verbose_name='Краткое название'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен'
    )

    class Meta:
        verbose_name = 'Тип нагрузки'
        verbose_name_plural = 'Типы нагрузки'
        ordering = ['name']

    def __str__(self):
        return self.name


class Timesheet(models.Model):
    """
    Журнал почасовки преподавателя за период (например, месяц).
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='timesheets',
        verbose_name='Преподаватель'
    )
    year = models.IntegerField(
        verbose_name='Год'
    )
    month = models.IntegerField(
        verbose_name='Месяц',
        validators=[MinValueValidator(1), models.MaxValueValidator(12)]
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Создан'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Обновлен'
    )

    class Meta:
        verbose_name = 'Журнал почасовки'
        verbose_name_plural = 'Журналы почасовки'
        unique_together = ['user', 'year', 'month']
        ordering = ['-year', '-month', 'user']

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.month}/{self.year}"

    def get_total_hours(self):
        """
        Подсчет общего количества часов по всем записям.
        """
        return sum(
            entry.hours for entry in self.entries.all()
        )


class TimesheetEntry(models.Model):
    """
    Запись в журнале почасовки (одна строка таблицы).
    """
    timesheet = models.ForeignKey(
        Timesheet,
        on_delete=models.CASCADE,
        related_name='entries',
        verbose_name='Журнал'
    )
    date = models.DateField(
        verbose_name='Дата'
    )
    workload_type = models.ForeignKey(
        WorkloadType,
        on_delete=models.PROTECT,
        related_name='entries',
        verbose_name='Тип нагрузки'
    )
    hours = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name='Часы'
    )
    subject = models.CharField(
        max_length=300,
        blank=True,
        verbose_name='Дисциплина'
    )
    group = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Группа'
    )
    notes = models.TextField(
        blank=True,
        verbose_name='Примечания'
    )

    class Meta:
        verbose_name = 'Запись журнала'
        verbose_name_plural = 'Записи журналов'
        ordering = ['date', 'workload_type']
        indexes = [
            models.Index(fields=['timesheet', 'date']),
        ]

    def __str__(self):
        return f"{self.date} - {self.workload_type.short_name}: {self.hours} ч."



