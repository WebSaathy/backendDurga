from django.shortcuts import render

from .models import Years, Class, Achievements,TrophiesCollection,StudentSays
from .serializers import AchievementsSerializer, YearsSerializer, ClassSerializer,TrophiesSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.request import Request
# Create your views here.

class AchievementsList(APIView):
    def get(self, request: Request):
        achievements = Achievements.objects.all()
        serializers = AchievementsSerializer(achievements, many=True)
        return Response(serializers.data)
class Trophies(APIView):
    def get(self,request: Request):
        trophies = TrophiesCollection.objects.all()
        serializers = TrophiesSerializer(trophies,many=True)
        return Response(serializers.data)

class YearsList(APIView):
    def get(self, request: Request):
        years = Years.objects.all()
        serializers = YearsSerializer(years, many=True)
        return Response(serializers.data)
class ClassList(APIView):
    def get(self, request: Request):
        classes = Class.objects.all()
        serializers = ClassSerializer(classes, many=True)
        return Response(serializers.data)
