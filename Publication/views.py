from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import (
    SchoolPublication,
    TeacherPublication,
    StudentPublication
)
from .serializers import (
    SchoolPublicationSerializer,
    TeacherPublicationSerializer,
    StudentPublicationSerializer
)



class SchoolPublicationList(APIView):

    def get(self, request):
        publications = SchoolPublication.objects.all()
        serializer = SchoolPublicationSerializer(publications, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class SchoolPublicationDetail(APIView):

    def get(self, request, pk):
        try:
            publication = SchoolPublication.objects.get(pk=pk)
        except SchoolPublication.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        serializer = SchoolPublicationSerializer(publication)
        return Response(serializer.data)
    
class TeacherPublicationList(APIView):

    def get(self, request):
        publications = TeacherPublication.objects.all()
        serializer = TeacherPublicationSerializer(publications, many=True)
        return Response(serializer.data)
    
class TeacherPublicationDetail(APIView):

    def get(self, request, pk):
        try:
            publication = TeacherPublication.objects.get(pk=pk)
        except TeacherPublication.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        serializer = TeacherPublicationSerializer(publication)
        return Response(serializer.data)
    
class StudentPublicationList(APIView):

    def get(self, request):
        publications = StudentPublication.objects.all()
        serializer = StudentPublicationSerializer(publications, many=True)
        return Response(serializer.data)
    
class StudentPublicationDetail(APIView):

    def get(self, request, pk):
        try:
            publication = StudentPublication.objects.get(pk=pk)
        except StudentPublication.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        serializer = StudentPublicationSerializer(publication)
        return Response(serializer.data)