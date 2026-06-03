from django.contrib import admin
from .models import Attendance, AttendanceReport


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'status', 'subject', 'class_grade', 'marked_by')
    list_filter = ('status', 'date', 'class_grade')
    search_fields = ('student__admission_number', 'student__user__first_name',
                     'student__user__last_name', 'remarks')
    date_hierarchy = 'date'


@admin.register(AttendanceReport)
class AttendanceReportAdmin(admin.ModelAdmin):
    list_display = ('student', 'month', 'year', 'total_days', 'present_days', 'percentage')
    list_filter = ('month', 'year')
    search_fields = ('student__admission_number', 'student__user__first_name', 'student__user__last_name')
