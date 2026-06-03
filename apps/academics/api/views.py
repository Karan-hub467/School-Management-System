from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from apps.academics.models import ClassGrade, Section, Subject, Exam, ExamResult, Timetable
from .serializers import (ClassGradeSerializer, SectionSerializer, SubjectSerializer,
                          ExamSerializer, ExamResultSerializer, TimetableSerializer)


class ClassGradeViewSet(viewsets.ModelViewSet):
    queryset = ClassGrade.objects.all()
    serializer_class = ClassGradeSerializer
    ordering_fields = ['order']


class SectionViewSet(viewsets.ModelViewSet):
    queryset = Section.objects.all()
    serializer_class = SectionSerializer
    filterset_fields = ['class_grade']


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    search_fields = ['name', 'code']
    filterset_fields = ['subject_type', 'classes']


class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all()
    serializer_class = ExamSerializer
    search_fields = ['name']
    filterset_fields = ['class_grade', 'term', 'academic_year', 'is_published']


class ExamResultViewSet(viewsets.ModelViewSet):
    queryset = ExamResult.objects.all()
    serializer_class = ExamResultSerializer
    filterset_fields = ['exam', 'student', 'subject', 'grade']
    search_fields = ['student__user__first_name', 'student__user__last_name']


class TimetableViewSet(viewsets.ModelViewSet):
    queryset = Timetable.objects.all()
    serializer_class = TimetableSerializer
    filterset_fields = ['class_grade', 'section', 'day_of_week', 'is_active']
