from rest_framework import serializers
from apps.attendance.models import Attendance, AttendanceReport


class AttendanceSerializer(serializers.ModelSerializer):
    student_name = serializers.SerializerMethodField()
    subject_name = serializers.SerializerMethodField()
    class_name = serializers.SerializerMethodField()

    class Meta:
        model = Attendance
        fields = '__all__'

    def get_student_name(self, obj):
        return obj.student.user.get_full_name()

    def get_subject_name(self, obj):
        return obj.subject.name if obj.subject else ''

    def get_class_name(self, obj):
        return obj.class_grade.name if obj.class_grade else ''


class AttendanceReportSerializer(serializers.ModelSerializer):
    student_name = serializers.SerializerMethodField()

    class Meta:
        model = AttendanceReport
        fields = '__all__'

    def get_student_name(self, obj):
        return obj.student.user.get_full_name()
