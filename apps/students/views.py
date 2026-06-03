from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q
from .models import Student, StudentDocument
from .forms import StudentForm, StudentDocumentForm


class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 20

    def get_queryset(self):
        queryset = Student.objects.select_related('user', 'class_grade', 'section')
        search = self.request.GET.get('search', '')
        class_id = self.request.GET.get('class', '')
        section_id = self.request.GET.get('section', '')

        if search:
            queryset = queryset.filter(
                Q(user__first_name__icontains=search) |
                Q(user__last_name__icontains=search) |
                Q(admission_number__icontains=search) |
               Q(user__email__icontains=search)
            )
        if class_id:
            queryset = queryset.filter(class_grade_id=class_id)
        if section_id:
            queryset = queryset.filter(section_id=section_id)

        user = self.request.user
        if user.is_teacher():
            from apps.teachers.models import Teacher
            try:
                teacher = Teacher.objects.get(user=user)
                queryset = queryset.filter(class_grade__in=teacher.classes.all())
            except Teacher.DoesNotExist:
                pass
        elif user.is_parent():
            queryset = queryset.filter(parent=user)
        elif user.is_student():
            try:
                student = Student.objects.get(user=user)
                queryset = queryset.filter(id=student.id)
            except Student.DoesNotExist:
                pass

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from apps.academics.models import ClassGrade, Section
        context['classes'] = ClassGrade.objects.all()
        context['sections'] = Section.objects.all()
        context['search'] = self.request.GET.get('search', '')
        context['selected_class'] = self.request.GET.get('class', '')
        context['selected_section'] = self.request.GET.get('section', '')
        return context


class StudentDetailView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['documents'] = self.object.documents.all()
        from apps.academics.models import ExamResult
        context['exam_results'] = ExamResult.objects.filter(student=self.object).select_related('exam', 'subject')
        from apps.attendance.models import Attendance
        context['attendance'] = Attendance.objects.filter(student=self.object).order_by('-date')[:30]
        from apps.finance.models import FeePayment
        context['payments'] = FeePayment.objects.filter(student=self.object).order_by('-payment_date')[:10]
        return context


class StudentCreateView(LoginRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        messages.success(self.request, 'Student added successfully.')
        return super().form_valid(form)


class StudentUpdateView(LoginRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

    def get_initial(self):
        initial = super().get_initial()
        if self.object.user:
            initial['first_name'] = self.object.user.first_name
            initial['last_name'] = self.object.user.last_name
            initial['email'] = self.object.user.email
            initial['username'] = self.object.user.username
        return initial

    def form_valid(self, form):
        user = self.object.user
        if user:
            user.first_name = form.cleaned_data.get('first_name', user.first_name)
            user.last_name = form.cleaned_data.get('last_name', user.last_name)
            user.email = form.cleaned_data.get('email', user.email)
            if form.cleaned_data.get('password'):
                user.set_password(form.cleaned_data['password'])
            user.save()
        messages.success(self.request, 'Student updated successfully.')
        return super().form_valid(form)


class StudentDeleteView(LoginRequiredMixin, DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')
    context_object_name = 'student'

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Student deleted successfully.')
        return super().delete(request, *args, **kwargs)


class StudentDocumentCreateView(LoginRequiredMixin, CreateView):
    model = StudentDocument
    form_class = StudentDocumentForm
    template_name = 'students/document_form.html'

    def form_valid(self, form):
        form.instance.student_id = self.kwargs['student_id']
        messages.success(self.request, 'Document uploaded successfully.')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('student_detail', kwargs={'pk': self.kwargs['student_id']})
