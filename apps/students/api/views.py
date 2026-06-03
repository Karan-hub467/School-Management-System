from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from apps.students.models import Student, StudentDocument
from .serializers import StudentListSerializer, StudentDetailSerializer, StudentDocumentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.select_related('user', 'class_grade', 'section').all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['class_grade', 'section', 'gender', 'is_active']
    search_fields = ['user__first_name', 'user__last_name', 'admission_number', 'user__email']
    ordering_fields = ['admission_number', 'user__first_name', 'admission_date']

    def get_serializer_class(self):
        if self.action == 'list':
            return StudentListSerializer
        return StudentDetailSerializer

    def get_queryset(self):
        user = self.request.user
        queryset = super().get_queryset()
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


class StudentDocumentViewSet(viewsets.ModelViewSet):
    queryset = StudentDocument.objects.all()
    serializer_class = StudentDocumentSerializer
    filterset_fields = ['student', 'document_type']
