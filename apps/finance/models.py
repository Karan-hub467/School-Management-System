from django.db import models
from django.conf import settings


class FeeStructure(models.Model):
    name = models.CharField(max_length=200, help_text='e.g., Annual Tuition Fee')
    class_grade = models.ForeignKey(
        'academics.ClassGrade', on_delete=models.CASCADE,
        related_name='fee_structures'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    term = models.PositiveSmallIntegerField(choices=[(1, 'Term 1'), (2, 'Term 2'), (3, 'Term 3')])
    academic_year = models.CharField(max_length=20, default='2026')
    due_date = models.DateField()
    is_optional = models.BooleanField(default=False)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-academic_year', 'term']
        unique_together = ['name', 'class_grade', 'term', 'academic_year']

    def __str__(self):
        return f"{self.name} - {self.class_grade.name} ({self.academic_year} Term {self.term})"


class FeePayment(models.Model):
    PAYMENT_METHODS = [
        ('cash', 'Cash'),
        ('bank_transfer', 'Bank Transfer'),
        ('mpesa', 'M-Pesa'),
        ('cheque', 'Cheque'),
        ('card', 'Card'),
    ]

    student = models.ForeignKey(
        'students.Student', on_delete=models.CASCADE,
        related_name='fee_payments'
    )
    fee_structure = models.ForeignKey(
        FeeStructure, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='payments'
    )
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, default='cash')
    transaction_id = models.CharField(max_length=100, blank=True)
    receipt_number = models.CharField(max_length=50, unique=True)
    term = models.PositiveSmallIntegerField(choices=[(1, 'Term 1'), (2, 'Term 2'), (3, 'Term 3')])
    academic_year = models.CharField(max_length=20, default='2026')
    notes = models.TextField(blank=True)
    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, related_name='recorded_payments'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"{self.receipt_number} - {self.student} ({self.amount_paid})"

    def save(self, *args, **kwargs):
        if not self.receipt_number:
            last = FeePayment.objects.order_by('-id').first()
            num = (last.id + 1) if last else 1
            self.receipt_number = f"RCP{num:06d}"
        super().save(*args, **kwargs)


class Expense(models.Model):
    EXPENSE_CATEGORIES = [
        ('salary', 'Salaries'),
        ('utilities', 'Utilities'),
        ('maintenance', 'Maintenance'),
        ('supplies', 'Supplies'),
        ('equipment', 'Equipment'),
        ('transport', 'Transport'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=EXPENSE_CATEGORIES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    description = models.TextField(blank=True)
    receipt = models.FileField(upload_to='expenses/', blank=True, null=True)
    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, related_name='recorded_expenses'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.title} ({self.amount})"
