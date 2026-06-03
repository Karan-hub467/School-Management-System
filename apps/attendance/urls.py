from django.urls import path
from . import views

urlpatterns = [
    path('', views.AttendanceListView.as_view(), name='attendance_list'),
    path('take/', views.TakeAttendanceView.as_view(), name='take_attendance'),
    path('save/', views.save_attendance, name='save_attendance'),
]
