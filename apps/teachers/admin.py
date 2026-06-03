from django.contrib import admin
from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'user', 'qualification', 'employment_type',
                    'experience_years', 'is_active', 'date_joined')
    list_filter = ('is_active', 'employment_type', 'gender', 'date_joined')
    search_fields = ('employee_id', 'user__first_name', 'user__last_name',
                     'user__email', 'qualification')
    filter_horizontal = ('subjects', 'classes')
    readonly_fields = ('employee_id', 'date_joined')

    fieldsets = (
        ('User Information', {'fields': ('user', 'employee_id')}),
        ('Personal Details', {'fields': ('date_of_birth', 'gender', 'national_id',
         'emergency_contact', 'address', 'city', 'state', 'postal_code')}),
        ('Professional', {'fields': ('qualification', 'specialization',
         'experience_years', 'employment_type')}),
        ('Assignments', {'fields': ('subjects', 'classes')}),
        ('Status', {'fields': ('is_active',)}),
    )
