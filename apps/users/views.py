from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, UpdateView
from django.contrib import messages
from django.urls import reverse_lazy
from .models import User, Notification
from .forms import UserProfileForm
from apps.students.models import Student
from apps.teachers.models import Teacher
from apps.academics.models import ExamResult
from apps.attendance.models import Attendance
from apps.finance.models import FeePayment
from apps.communication.models import Announcement
from django.db.models import Count, Sum, Avg
from django.utils import timezone
from datetime import timedelta


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        today = timezone.now().date()
        week_ago = today - timedelta(days=7)

        if user.is_admin() or user.is_superuser:
            context['total_students'] = Student.objects.count()
            context['total_teachers'] = Teacher.objects.count()
            context['total_users'] = User.objects.count()
            context['recent_announcements'] = Announcement.objects.filter(
                created_at__gte=week_ago)[:5]
            context['recent_payments'] = FeePayment.objects.filter(
                payment_date__gte=week_ago)[:5]
            context['attendance_today'] = Attendance.objects.filter(date=today).count()
            context['average_performance'] = ExamResult.objects.aggregate(
                avg=Avg('marks_obtained'))['avg'] or 0
        elif user.is_teacher():
            try:
                teacher = Teacher.objects.get(user=user)
                context['my_classes'] = teacher.classes.all()
                context['my_subjects'] = teacher.subjects.all()
                context['total_students'] = Student.objects.filter(
                    class_grade__in=teacher.classes.all()).count()
                context['recent_announcements'] = Announcement.objects.filter(
                    created_at__gte=week_ago)[:5]
            except Teacher.DoesNotExist:
                pass
        elif user.is_student():
            try:
                student = Student.objects.get(user=user)
                context['my_class'] = student.class_grade
                context['my_section'] = student.section
                results = ExamResult.objects.filter(student=student)
                context['my_results'] = results[:5]
                context['average_grade'] = results.aggregate(avg=Avg('marks_obtained'))['avg'] or 0
                context['attendance_count'] = Attendance.objects.filter(
                    student=student, date__gte=week_ago).count()
                context['total_classes'] = Attendance.objects.filter(
                    student=student, date__gte=week_ago).count() or 1
                context['fee_balance'] = student.fee_balance
            except Student.DoesNotExist:
                pass
        elif user.is_parent():
            children = Student.objects.filter(parent=user)
            context['children'] = children
            context['recent_announcements'] = Announcement.objects.filter(
                created_at__gte=week_ago)[:5]

        context['unread_notifications'] = Notification.objects.filter(
            recipient=user, is_read=False).count()
        return context


class ProfileView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserProfileForm
    template_name = 'users/profile.html'
    success_url = reverse_lazy('profile')

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Profile updated successfully.')
        return super().form_valid(form)
