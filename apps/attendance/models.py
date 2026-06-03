from django.db import models
from django.conf import settings
from apps.academics.models import ClassGrade, Subject


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('excused', 'Excused'),
    ]

    student = models.ForeignKey(
        'students.Student', on_delete=models.CASCADE,
        related_name='attendance_records'
    )
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='present')
    subject = models.ForeignKey(
        Subject, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='attendance_records'
    )
    class_grade = models.ForeignKey(
        ClassGrade, on_delete=models.SET_NULL,
        null=True, related_name='attendance_records'
    )
    marked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, related_name='marked_attendance'
    )
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', 'student']
        unique_together = ['student', 'date', 'subject']

    def __str__(self):
        return f"{self.student} - {self.date} ({self.get_status_display()})"


class AttendanceReport(models.Model):
    student = models.ForeignKey(
        'students.Student', on_delete=models.CASCADE,
        related_name='attendance_reports'
    )
    month = models.PositiveSmallIntegerField()
    year = models.PositiveSmallIntegerField()
    total_days = models.PositiveIntegerField(default=0)
    present_days = models.PositiveIntegerField(default=0)
    absent_days = models.PositiveIntegerField(default=0)
    late_days = models.PositiveIntegerField(default=0)
    excused_days = models.PositiveIntegerField(default=0)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)

    class Meta:
        unique_together = ['student', 'month', 'year']
        ordering = ['-year', '-month']

    def __str__(self):
        return f"{self.student} - {self.month}/{self.year} ({self.percentage}%)"
