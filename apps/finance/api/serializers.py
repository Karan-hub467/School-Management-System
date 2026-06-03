from rest_framework import serializers
from apps.finance.models import FeeStructure, FeePayment, Expense


class FeeStructureSerializer(serializers.ModelSerializer):
    class_grade_name = serializers.SerializerMethodField()

    class Meta:
        model = FeeStructure
        fields = '__all__'

    def get_class_grade_name(self, obj):
        return obj.class_grade.name if obj.class_grade else ''


class FeePaymentSerializer(serializers.ModelSerializer):
    student_name = serializers.SerializerMethodField()
    recorded_by_name = serializers.SerializerMethodField()

    class Meta:
        model = FeePayment
        fields = '__all__'
        read_only_fields = ('receipt_number', 'created_at')

    def get_student_name(self, obj):
        return obj.student.user.get_full_name()

    def get_recorded_by_name(self, obj):
        return obj.recorded_by.get_full_name() if obj.recorded_by else ''


class ExpenseSerializer(serializers.ModelSerializer):
    recorded_by_name = serializers.SerializerMethodField()

    class Meta:
        model = Expense
        fields = '__all__'

    def get_recorded_by_name(self, obj):
        return obj.recorded_by.get_full_name() if obj.recorded_by else ''
