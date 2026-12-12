from rest_framework import serializers
from .models import InternshipRequest, CustomUser


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'student_id', 'faculty']


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    student_username = serializers.ReadOnlyField(source='student.username')

    class Meta:
        model = InternshipRequest
        fields = ['id', 'student', 'student_username', 'company_name', 'position',
                  'start_date', 'end_date', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']