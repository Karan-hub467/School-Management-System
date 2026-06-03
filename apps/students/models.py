from django.db import models
from django.conf import settings
from apps.academics.models import ClassGrade, Section


class Student(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )
    admission_number = models.CharField(max_length=20, unique=True)
    admission_date = models.DateField(auto_now_add=True)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    blood_group = models.CharField(max_length=5, blank=True)
    class_grade = models.ForeignKey(
        ClassGrade, on_delete=models.SET_NULL,
        null=True, related_name='students'
    )
    section = models.ForeignKey(
        Section, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='students'
    )
    parent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='children',
        limit_choices_to={'role': 'parent'}
    )
    parent_phone = models.CharField(max_length=15, blank=True)
    parent_email = models.EmailField(blank=True)
    emergency_contact = models.CharField(max_length=15, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    nationality = models.CharField(max_length=100, default='Kenyan')
    medical_info = models.TextField(blank=True, help_text='Any medical conditions or allergies')
    previous_school = models.CharField(max_length=200, blank=True)
    academic_year = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    fee_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['admission_number']

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.admission_number})"

    def save(self, *args, **kwargs):
        if not self.admission_number:
            last = Student.objects.order_by('-id').first()
            num = (last.id + 1) if last else 1
            self.admission_number = f"STU{num:05d}"
        super().save(*args, **kwargs)


class StudentDocument(models.Model):
    DOCUMENT_TYPES = [
        ('birth_cert', 'Birth Certificate'),
        ('report_card', 'Report Card'),
        ('transfer', 'Transfer Letter'),
        ('medical', 'Medical Report'),
        ('other', 'Other'),
    ]

    student = models.ForeignKey(
        Student, on_delete=models.CASCADE,
        related_name='documents'
    )
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.student.admission_number} - {self.title}"
