from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (ClassGradeViewSet, SectionViewSet, SubjectViewSet,
                    ExamViewSet, ExamResultViewSet, TimetableViewSet)

router = DefaultRouter()
router.register(r'classes', ClassGradeViewSet)
router.register(r'sections', SectionViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'exams', ExamViewSet)
router.register(r'exam-results', ExamResultViewSet)
router.register(r'timetables', TimetableViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
