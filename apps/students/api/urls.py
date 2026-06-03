from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, StudentDocumentViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'student-documents', StudentDocumentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
