from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'middle_name', 'position', 'is_head_of_department')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
    list_filter = ('position',)


# Настройка групп ролей
# Можно выполнить через Django admin или команду manage.py
def setup_user_groups():
    """
    Создание групп ролей для системы.
    Вызывается через management command или миграцию данных.
    """
    groups_to_create = [
        ('Преподаватель', 'Преподаватель кафедры'),
        ('Завкафедры', 'Заведующий кафедрой'),
    ]
    
    for name, description in groups_to_create:
        group, created = Group.objects.get_or_create(name=name)
        if created:
            group.name = name
            group.save()



