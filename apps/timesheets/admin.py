from django.contrib import admin
from .models import WorkloadType, Timesheet, TimesheetEntry


@admin.register(WorkloadType)
class WorkloadTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_name', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'short_name')


class TimesheetEntryInline(admin.TabularInline):
    model = TimesheetEntry
    extra = 0
    fields = ('date', 'workload_type', 'hours', 'subject', 'group')
    ordering = ['date']


@admin.register(Timesheet)
class TimesheetAdmin(admin.ModelAdmin):
    list_display = ('user', 'year', 'month', 'created_at', 'get_total_hours')
    list_filter = ('year', 'month', 'user')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
    inlines = [TimesheetEntryInline]

    def get_total_hours(self, obj):
        return obj.get_total_hours()
    get_total_hours.short_description = 'Всего часов'


@admin.register(TimesheetEntry)
class TimesheetEntryAdmin(admin.ModelAdmin):
    list_display = ('timesheet', 'date', 'workload_type', 'hours', 'subject')
    list_filter = ('workload_type', 'date')
    search_fields = ('subject', 'timesheet__user__username')
    date_hierarchy = 'date'



