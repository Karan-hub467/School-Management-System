from django.db import models
from django.conf import settings
from apps.academics.models import ClassGrade, Subject


class Teacher(models.Model):
    EMPLOYMENT_TYPE = [
        ('permanent', 'Permanent'),
        ('contract', 'Contract'),
        ('part_time', 'Part Time'),
        ('intern', 'Intern'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='teacher_profile'
    )
    employee_id = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10, choices=[
        ('male', 'Male'), ('female', 'Female'), ('other', 'Other')
    ])
    qualification = models.CharField(max_length=200)
    specialization = models.CharField(max_length=200, blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_TYPE, default='permanent')
    date_joined = models.DateField(auto_now_add=True)
    emergency_contact = models.CharField(max_length=15, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    national_id = models.CharField(max_length=20, blank=True, verbose_name='National ID/Passport')
    is_active = models.BooleanField(default=True)
    subjects = models.ManyToManyField(Subject, related_name='teachers', blank=True)
    classes = models.ManyToManyField(ClassGrade, related_name='class_teachers', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['employee_id']

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.employee_id})"

    def save(self, *args, **kwargs):
        if not self.employee_id:
            last = Teacher.objects.order_by('-id').first()
            num = (last.id + 1) if last else 1
            self.employee_id = f"TCH{num:05d}"
        super().save(*args, **kwargs)
