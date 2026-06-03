from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class ClassGrade(models.Model):
    name = models.CharField(max_length=50, unique=True, help_text='e.g., Grade 1, Form 1')
    code = models.CharField(max_length=10, unique=True, help_text='e.g., G1, F1')
    order = models.PositiveIntegerField(unique=True, help_text='Display order')
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Class/Grade'
        verbose_name_plural = 'Classes/Grades'
        ordering = ['order']

    def __str__(self):
        return self.name


class Section(models.Model):
    name = models.CharField(max_length=50, help_text='e.g., A, B, Blue')
    class_grade = models.ForeignKey(ClassGrade, on_delete=models.CASCADE, related_name='sections')
    code = models.CharField(max_length=10, blank=True)

    class Meta:
        ordering = ['class_grade', 'name']
        unique_together = ['name', 'class_grade']

    def __str__(self):
        return f"{self.class_grade.name} - {self.name}"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = f"{self.class_grade.code}{self.name[0].upper()}"
        super().save(*args, **kwargs)


class Subject(models.Model):
    SUBJECT_TYPES = [
        ('core', 'Core'),
        ('elective', 'Elective'),
        ('co_curricular', 'Co-curricular'),
    ]

    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    subject_type = models.CharField(max_length=20, choices=SUBJECT_TYPES, default='core')
    description = models.TextField(blank=True)
    is_lab = models.BooleanField(default=False)
    max_marks = models.PositiveIntegerField(default=100)
    pass_marks = models.PositiveIntegerField(default=40)
    classes = models.ManyToManyField(ClassGrade, related_name='subjects')

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})"


class Exam(models.Model):
    TERM_CHOICES = [
        (1, 'Term 1'),
        (2, 'Term 2'),
        (3, 'Term 3'),
    ]

    name = models.CharField(max_length=200, help_text='e.g., End of Term Examination')
    term = models.PositiveSmallIntegerField(choices=TERM_CHOICES)
    academic_year = models.CharField(max_length=20, default='2026')
    class_grade = models.ForeignKey(ClassGrade, on_delete=models.CASCADE, related_name='exams')
    start_date = models.DateField()
    end_date = models.DateField()
    is_published = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-academic_year', '-start_date']
        unique_together = ['name', 'term', 'academic_year', 'class_grade']

    def __str__(self):
        return f"{self.name} - {self.class_grade.name} ({self.academic_year})"

    @property
    def total_students(self):
        return self.class_grade.students.count()

    @property
    def average_score(self):
        results = ExamResult.objects.filter(exam=self)
        if results.exists():
            return results.aggregate(avg=models.Avg('marks_obtained'))['avg']
        return 0


class ExamResult(models.Model):
    GRADE_CHOICES = [
        ('A', 'A - Excellent'),
        ('B', 'B - Good'),
        ('C', 'C - Average'),
        ('D', 'D - Below Average'),
        ('E', 'E - Poor'),
        ('F', 'F - Fail'),
    ]

    student = models.ForeignKey(
        'students.Student', on_delete=models.CASCADE,
        related_name='exam_results'
    )
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='results')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='exam_results')
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES, blank=True)
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['exam', 'subject__name']
        unique_together = ['student', 'exam', 'subject']

    def __str__(self):
        return f"{self.student} - {self.subject} ({self.marks_obtained})"

    def save(self, *args, **kwargs):
        if not self.grade:
            percentage = (self.marks_obtained / self.subject.max_marks) * 100
            if percentage >= 80:
                self.grade = 'A'
            elif percentage >= 70:
                self.grade = 'B'
            elif percentage >= 60:
                self.grade = 'C'
            elif percentage >= 50:
                self.grade = 'D'
            elif percentage >= 40:
                self.grade = 'E'
            else:
                self.grade = 'F'
        super().save(*args, **kwargs)


class Timetable(models.Model):
    DAY_CHOICES = [
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
    ]

    class_grade = models.ForeignKey(ClassGrade, on_delete=models.CASCADE, related_name='timetables')
    section = models.ForeignKey(
        'academics.Section', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='timetables'
    )
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='timetables')
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='timetable_entries', limit_choices_to={'role': 'teacher'}
    )
    day_of_week = models.CharField(max_length=10, choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=50, blank=True)
    academic_year = models.CharField(max_length=20, default='2026')
    term = models.PositiveSmallIntegerField(choices=[(1, 'Term 1'), (2, 'Term 2'), (3, 'Term 3')], default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['class_grade', 'day_of_week', 'start_time']

    def __str__(self):
        return f"{self.class_grade} - {self.subject} ({self.get_day_of_week_display()} {self.start_time})"
