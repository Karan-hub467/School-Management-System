from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from apps.attendance.models import Attendance, AttendanceReport
from .serializers import AttendanceSerializer, AttendanceReportSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related('student__user', 'subject', 'class_grade').all()
    serializer_class = AttendanceSerializer
    filterset_fields = ['student', 'date', 'status', 'class_grade', 'subject']
    ordering_fields = ['-date']


class AttendanceReportViewSet(viewsets.ModelViewSet):
    queryset = AttendanceReport.objects.all()
    serializer_class = AttendanceReportSerializer
    filterset_fields = ['student', 'month', 'year']
