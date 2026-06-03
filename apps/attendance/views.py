from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, TemplateView, FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from .models import Attendance, AttendanceReport
from .forms import AttendanceForm
from apps.students.models import Student
from apps.academics.models import ClassGrade


class AttendanceListView(LoginRequiredMixin, ListView):
    model = Attendance
    template_name = 'attendance/attendance_list.html'
    context_object_name = 'attendances'
    paginate_by = 30

    def get_queryset(self):
        queryset = Attendance.objects.select_related(
            'student__user', 'subject', 'class_grade'
        )
        date = self.request.GET.get('date', '')
        class_id = self.request.GET.get('class', '')
        status = self.request.GET.get('status', '')

        if date:
            queryset = queryset.filter(date=date)
        if class_id:
            queryset = queryset.filter(class_grade_id=class_id)
        if status:
            queryset = queryset.filter(status=status)

        user = self.request.user
        if user.is_teacher():
            from apps.teachers.models import Teacher
            try:
                teacher = Teacher.objects.get(user=user)
                queryset = queryset.filter(
                    Q(class_grade__in=teacher.classes.all()) |
                    Q(marked_by=user)
                )
            except Teacher.DoesNotExist:
                pass
        elif user.is_student():
            try:
                student = Student.objects.get(user=user)
                queryset = queryset.filter(student=student)
            except Student.DoesNotExist:
                pass
        elif user.is_parent():
            queryset = queryset.filter(student__parent=user)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classes'] = ClassGrade.objects.all()
        context['status_choices'] = Attendance.STATUS_CHOICES
        context['selected_date'] = self.request.GET.get('date', '')
        context['selected_class'] = self.request.GET.get('class', '')
        context['selected_status'] = self.request.GET.get('status', '')
        return context


class TakeAttendanceView(LoginRequiredMixin, FormView):
    template_name = 'attendance/take_attendance.html'
    form_class = AttendanceForm

    def form_valid(self, form):
        date = form.cleaned_data['date']
        class_grade = form.cleaned_data['class_grade']
        subject = form.cleaned_data['subject']

        students = Student.objects.filter(is_active=True)
        if class_grade:
            students = students.filter(class_grade=class_grade)

        existing = Attendance.objects.filter(
            date=date, subject=subject
        ).values_list('student_id', flat=True)

        context = self.get_context_data()
        context['students'] = students
        context['attendance_date'] = date
        context['selected_class'] = class_grade
        context['selected_subject'] = subject
        context['existing_attendance'] = existing
        return self.render_to_response(context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classes'] = ClassGrade.objects.all()
        return context


def save_attendance(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        subject_id = request.POST.get('subject_id')
        class_id = request.POST.get('class_id')

        from apps.academics.models import Subject
        subject = Subject.objects.filter(id=subject_id).first() if subject_id else None
        class_grade = ClassGrade.objects.filter(id=class_id).first() if class_id else None

        student_ids = request.POST.getlist('student_ids')
        for student_id in student_ids:
            status = request.POST.get(f'status_{student_id}', 'present')
            remarks = request.POST.get(f'remarks_{student_id}', '')
            student = get_object_or_404(Student, id=student_id)

            Attendance.objects.update_or_create(
                student=student,
                date=date,
                subject=subject,
                defaults={
                    'status': status,
                    'class_grade': class_grade or student.class_grade,
                    'marked_by': request.user,
                    'remarks': remarks,
                }
            )

        messages.success(request, f'Attendance saved for {len(student_ids)} students.')
    return redirect('attendance_list')
