from django.urls import path
from . import views

urlpatterns = [
    path('', views.ReportDashboardView.as_view(), name='report_dashboard'),
    path('attendance/', views.AttendanceReportView.as_view(), name='report_attendance'),
    path('academic/', views.AcademicReportView.as_view(), name='report_academic'),
    path('fees/', views.FeeReportView.as_view(), name='report_fee'),
    path('student/<int:student_id>/report-card/', views.StudentReportCardView.as_view(), name='report_card'),
]
