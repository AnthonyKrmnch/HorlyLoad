from django.contrib.auth.models import User, Group
from django.db import models


class UserProfile(models.Model):
    """
    Расширение модели User для дополнительных данных преподавателя.
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='Пользователь'
    )
    middle_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='Отчество'
    )
    position = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Должность'
    )

    class Meta:
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.user.username})"

    def is_head_of_department(self):
        """
        Проверка, является ли пользователь завкафедры.
        """
        return self.user.groups.filter(name='Завкафедры').exists()



