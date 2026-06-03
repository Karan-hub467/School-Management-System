from django.contrib import admin
from .models import Student, StudentDocument


class StudentDocumentInline(admin.TabularInline):
    model = StudentDocument
    extra = 1


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('admission_number', 'user', 'class_grade', 'section',
                    'gender', 'is_active', 'fee_balance', 'admission_date')
    list_filter = ('is_active', 'gender', 'class_grade', 'section', 'admission_date')
    search_fields = ('admission_number', 'user__first_name', 'user__last_name',
                     'user__email', 'user__username')
    inlines = [StudentDocumentInline]
    readonly_fields = ('admission_number', 'admission_date')

    fieldsets = (
        ('User Information', {'fields': ('user', 'admission_number', 'admission_date')}),
        ('Personal Details', {'fields': ('date_of_birth', 'gender', 'blood_group',
         'nationality', 'medical_info')}),
        ('Academic Information', {'fields': ('class_grade', 'section', 'academic_year',
         'previous_school')}),
        ('Parent/Guardian', {'fields': ('parent', 'parent_phone', 'parent_email',
         'emergency_contact')}),
        ('Address', {'fields': ('address', 'city', 'state', 'postal_code')}),
        ('Financial', {'fields': ('fee_balance',)}),
        ('Status', {'fields': ('is_active',)}),
    )


@admin.register(StudentDocument)
class StudentDocumentAdmin(admin.ModelAdmin):
    list_display = ('student', 'document_type', 'title', 'uploaded_at')
    list_filter = ('document_type', 'uploaded_at')
    search_fields = ('student__admission_number', 'title')
