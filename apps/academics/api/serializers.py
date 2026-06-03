from rest_framework import serializers
from apps.academics.models import ClassGrade, Section, Subject, Exam, ExamResult, Timetable


class ClassGradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassGrade
        fields = '__all__'


class SectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Section
        fields = '__all__'


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'


class ExamSerializer(serializers.ModelSerializer):
    class_name = serializers.SerializerMethodField()

    class Meta:
        model = Exam
        fields = '__all__'
        read_only_fields = ('created_at',)

    def get_class_name(self, obj):
        return obj.class_grade.name if obj.class_grade else ''


class ExamResultSerializer(serializers.ModelSerializer):
    student_name = serializers.SerializerMethodField()
    subject_name = serializers.SerializerMethodField()

    class Meta:
        model = ExamResult
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'grade')

    def get_student_name(self, obj):
        return obj.student.user.get_full_name()

    def get_subject_name(self, obj):
        return obj.subject.name


class TimetableSerializer(serializers.ModelSerializer):
    class_name = serializers.SerializerMethodField()
    subject_name = serializers.SerializerMethodField()
    teacher_name = serializers.SerializerMethodField()

    class Meta:
        model = Timetable
        fields = '__all__'

    def get_class_name(self, obj):
        return obj.class_grade.name if obj.class_grade else ''

    def get_subject_name(self, obj):
        return obj.subject.name if obj.subject else ''

    def get_teacher_name(self, obj):
        return obj.teacher.get_full_name() if obj.teacher else ''
