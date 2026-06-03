from django.urls import path
from . import views

urlpatterns = [
    # Classes
    path('classes/', views.ClassGradeListView.as_view(), name='class_list'),
    path('classes/add/', views.ClassGradeCreateView.as_view(), name='class_add'),
    path('classes/<int:pk>/edit/', views.ClassGradeUpdateView.as_view(), name='class_edit'),
    # Subjects
    path('subjects/', views.SubjectListView.as_view(), name='subject_list'),
    path('subjects/add/', views.SubjectCreateView.as_view(), name='subject_add'),
    path('subjects/<int:pk>/edit/', views.SubjectUpdateView.as_view(), name='subject_edit'),
    # Exams
    path('exams/', views.ExamListView.as_view(), name='exam_list'),
    path('exams/add/', views.ExamCreateView.as_view(), name='exam_add'),
    path('exams/<int:pk>/', views.ExamDetailView.as_view(), name='exam_detail'),
    path('exams/<int:exam_id>/results/add/', views.ExamResultCreateView.as_view(), name='exam_result_add'),
    # Timetable
    path('timetable/', views.TimetableListView.as_view(), name='timetable_list'),
    path('timetable/add/', views.TimetableCreateView.as_view(), name='timetable_add'),
    path('timetable/<int:pk>/edit/', views.TimetableUpdateView.as_view(), name='timetable_edit'),
    path('timetable/<int:pk>/delete/', views.TimetableDeleteView.as_view(), name='timetable_delete'),
]
