from rest_framework import serializers
from .models import (
    SchoolPublication,
    TeacherPublication,
    StudentPublication
)


class SchoolPublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolPublication
        fields = "__all__"


class TeacherPublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherPublication
        fields = "__all__"


class StudentPublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentPublication
        fields = "__all__"