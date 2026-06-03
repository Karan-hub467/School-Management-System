from django.contrib import admin
from .models import FeeStructure, FeePayment, Expense


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ('name', 'class_grade', 'amount', 'term', 'academic_year', 'due_date', 'is_optional')
    list_filter = ('class_grade', 'term', 'academic_year', 'is_optional')
    search_fields = ('name', 'class_grade__name')


@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = ('receipt_number', 'student', 'amount_paid', 'payment_method',
                    'payment_date', 'term', 'academic_year')
    list_filter = ('payment_method', 'term', 'academic_year', 'payment_date')
    search_fields = ('receipt_number', 'student__admission_number',
                     'student__user__first_name', 'student__user__last_name')
    date_hierarchy = 'payment_date'


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'amount', 'date', 'recorded_by')
    list_filter = ('category', 'date')
    search_fields = ('title', 'description')
