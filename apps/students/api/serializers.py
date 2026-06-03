from rest_framework import serializers
from apps.students.models import Student, StudentDocument


class StudentDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentDocument
        fields = '__all__'
        read_only_fields = ('uploaded_at',)


class StudentListSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    class_name = serializers.SerializerMethodField()
    section_name = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ('id', 'admission_number', 'full_name', 'class_name',
                  'section_name', 'gender', 'is_active', 'fee_balance')

    def get_full_name(self, obj):
        return obj.user.get_full_name()

    def get_class_name(self, obj):
        return obj.class_grade.name if obj.class_grade else '-'

    def get_section_name(self, obj):
        return obj.section.name if obj.section else '-'


class StudentDetailSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField()
    documents = StudentDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = '__all__'

    def get_user(self, obj):
        return {
            'id': obj.user.id,
            'username': obj.user.username,
            'email': obj.user.email,
            'first_name': obj.user.first_name,
            'last_name': obj.user.last_name,
            'full_name': obj.user.get_full_name(),
            'phone_number': obj.user.phone_number,
        }
