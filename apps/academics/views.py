from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q, Avg
from .models import ClassGrade, Section, Subject, Exam, ExamResult, Timetable
from .forms import (ClassGradeForm, SectionForm, SubjectForm, ExamForm,
                    ExamResultForm, TimetableForm)
from apps.students.models import Student


class ClassGradeListView(LoginRequiredMixin, ListView):
    model = ClassGrade
    template_name = 'academics/class_list.html'
    context_object_name = 'classes'


class ClassGradeCreateView(LoginRequiredMixin, CreateView):
    model = ClassGrade
    form_class = ClassGradeForm
    template_name = 'academics/class_form.html'
    success_url = reverse_lazy('class_list')

    def form_valid(self, form):
        messages.success(self.request, 'Class created successfully.')
        return super().form_valid(form)


class ClassGradeUpdateView(LoginRequiredMixin, UpdateView):
    model = ClassGrade
    form_class = ClassGradeForm
    template_name = 'academics/class_form.html'
    success_url = reverse_lazy('class_list')

    def form_valid(self, form):
        messages.success(self.request, 'Class updated successfully.')
        return super().form_valid(form)


class SubjectListView(LoginRequiredMixin, ListView):
    model = Subject
    template_name = 'academics/subject_list.html'
    context_object_name = 'subjects'
    paginate_by = 20

    def get_queryset(self):
        queryset = Subject.objects.prefetch_related('classes')
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | Q(code__icontains=search)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.request.GET.get('search', '')
        return context


class SubjectCreateView(LoginRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'academics/subject_form.html'
    success_url = reverse_lazy('subject_list')

    def form_valid(self, form):
        messages.success(self.request, 'Subject created successfully.')
        return super().form_valid(form)


class SubjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'academics/subject_form.html'
    success_url = reverse_lazy('subject_list')

    def form_valid(self, form):
        messages.success(self.request, 'Subject updated successfully.')
        return super().form_valid(form)


class ExamListView(LoginRequiredMixin, ListView):
    model = Exam
    template_name = 'academics/exam_list.html'
    context_object_name = 'exams'
    paginate_by = 20

    def get_queryset(self):
        queryset = Exam.objects.select_related('class_grade')
        search = self.request.GET.get('search', '')
        class_id = self.request.GET.get('class', '')
        if search:
            queryset = queryset.filter(name__icontains=search)
        if class_id:
            queryset = queryset.filter(class_grade_id=class_id)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classes'] = ClassGrade.objects.all()
        context['search'] = self.request.GET.get('search', '')
        context['selected_class'] = self.request.GET.get('class', '')
        return context


class ExamCreateView(LoginRequiredMixin, CreateView):
    model = Exam
    form_class = ExamForm
    template_name = 'academics/exam_form.html'
    success_url = reverse_lazy('exam_list')

    def form_valid(self, form):
        messages.success(self.request, 'Exam created successfully.')
        return super().form_valid(form)


class ExamDetailView(LoginRequiredMixin, DetailView):
    model = Exam
    template_name = 'academics/exam_detail.html'
    context_object_name = 'exam'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        results = ExamResult.objects.filter(exam=self.object).select_related(
            'student__user', 'subject'
        )
        context['results'] = results
        context['subjects'] = Subject.objects.filter(classes=self.object.class_grade)
        context['students'] = Student.objects.filter(class_grade=self.object.class_grade)
        return context


class ExamResultCreateView(LoginRequiredMixin, CreateView):
    model = ExamResult
    form_class = ExamResultForm
    template_name = 'academics/result_form.html'

    def get_initial(self):
        initial = super().get_initial()
        initial['exam'] = self.kwargs['exam_id']
        return initial

    def form_valid(self, form):
        form.instance.exam_id = self.kwargs['exam_id']
        messages.success(self.request, 'Result added successfully.')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('exam_detail', kwargs={'pk': self.kwargs['exam_id']})


class TimetableListView(LoginRequiredMixin, ListView):
    model = Timetable
    template_name = 'academics/timetable_list.html'
    context_object_name = 'timetables'

    def get_queryset(self):
        queryset = Timetable.objects.select_related(
            'class_grade', 'section', 'subject', 'teacher'
        )
        class_id = self.request.GET.get('class', '')
        day = self.request.GET.get('day', '')
        if class_id:
            queryset = queryset.filter(class_grade_id=class_id)
        if day:
            queryset = queryset.filter(day_of_week=day)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classes'] = ClassGrade.objects.all()
        context['days'] = Timetable.DAY_CHOICES
        context['selected_class'] = self.request.GET.get('class', '')
        context['selected_day'] = self.request.GET.get('day', '')
        return context


class TimetableCreateView(LoginRequiredMixin, CreateView):
    model = Timetable
    form_class = TimetableForm
    template_name = 'academics/timetable_form.html'
    success_url = reverse_lazy('timetable_list')

    def form_valid(self, form):
        messages.success(self.request, 'Timetable entry created successfully.')
        return super().form_valid(form)


class TimetableUpdateView(LoginRequiredMixin, UpdateView):
    model = Timetable
    form_class = TimetableForm
    template_name = 'academics/timetable_form.html'
    success_url = reverse_lazy('timetable_list')

    def form_valid(self, form):
        messages.success(self.request, 'Timetable entry updated successfully.')
        return super().form_valid(form)


class TimetableDeleteView(LoginRequiredMixin, DeleteView):
    model = Timetable
    template_name = 'academics/timetable_confirm_delete.html'
    success_url = reverse_lazy('timetable_list')
    context_object_name = 'timetable'

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Timetable entry deleted successfully.')
        return super().delete(request, *args, **kwargs)
