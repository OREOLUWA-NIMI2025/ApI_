from rest_framework import serializers
from .models import Student, Course

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["id","first_name", "last_name", "age", "course"]



class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["name","description"]






        