# from django.shortcuts import render
# from rest_framework.response import Response
# from rest_framework.viewsets import ReadOnlyModelViewSet
# from rest_framework.views import APIView
# from .serializers import ActivitiesSerializer, UniformedAndServiceBaseActivitiesSerializer, SportsAchievementsSerializer, SchoolCaptainSerializer, ClubsAndHouseCaptainSerializer, FacilitySerializer, CommunityProgramSerializer
# from .models import Activities, UniformedAndServiceBaseActivities, SportsAchievements, SchoolCaptain, ClubsAndHouseCaptain, Facility, CommunityProgram
# # Create your views here.

# # class ActivitiesList(APIView):
# #     def get(self,  request):
# #         activities= Activities.objects.all()
# #         serializers= ActivitiesSerializer(activities,many=True)
# #         return Response(serializers.data)
    
# class ActivitiesViewSet(ReadOnlyModelViewSet):
#     queryset = Activities.objects.all()
#     serializer_class = ActivitiesSerializer

#     def get_serializer_context(self):
#         context = super().get_serializer_context()

#         # Detect language from URL
#         lang = self.request.GET.get("lang")

#         # If not provided, default to English
#         if not lang:
#             lang = "en"

#         context["lang"] = lang
#         return context

# class UniformedAndServiceBaseActivitiesList(APIView):
#     def get(self,request):
#         uniformed = UniformedAndServiceBaseActivities.objects.all()
#         serializers = UniformedAndServiceBaseActivitiesSerializer(uniformed, many=True)
#         return Response(serializers.data)
    
# class SportsAchievementsList(APIView):
#     def get(self,request):
#         sports = SportsAchievements.objects.all()
#         serializers = SportsAchievementsSerializer(sports, many=True)
#         return Response(serializers.data)
# class SchoolCaptainList(APIView):
#     def get(self,request):
#         school_captain = SchoolCaptain.objects.all()
#         serializers = SchoolCaptainSerializer(school_captain, many=True)
#         return Response(serializers.data)
    
# class ClubsAndHouseCaptainList(APIView):
#     def get(self,request):
#         clubs_and_house_captain = ClubsAndHouseCaptain.objects.all()
#         serializers = ClubsAndHouseCaptainSerializer(clubs_and_house_captain, many=True)
#         return Response(serializers.data)
    
# class FacilityList(APIView):
#     def get(self,request):
#         facilities = Facility.objects.all()
#         serializers = FacilitySerializer(facilities, many=True)
#         return Response(serializers.data)
# class CommunityProgramList(APIView):
#     def get(self,request):
#         community_programs = CommunityProgram.objects.all()
#         serializers = CommunityProgramSerializer(community_programs, many=True)
#         return Response(serializers.data)


# views.py
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework import viewsets
from .models import (
    Activities,
    UniformedAndServiceBaseActivities,
    SportsAchievements,
    SchoolCaptain,
    ClubsAndHouseCaptain,
    Facility,
    CommunityProgram,
    FeatureFacility,
    FeatureFacilityDescription
)
from .serializers import (
    ActivitiesSerializer,
    UniformedAndServiceBaseActivitiesSerializer,
    SportsAchievementsSerializer,
    SchoolCaptainSerializer,
    ClubsAndHouseCaptainSerializer,
    FacilitySerializer,
    CommunityProgramSerializer,
    FeatureFacilitySerializer,
    FeatureFacilityDescriptionSerializer
)

class LanguageContextMixin:
    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        # Priority: ?lang= -> Accept-Language header -> default 'en'
        lang = self.request.GET.get('lang')
        if not lang:
            accept = self.request.headers.get('Accept-Language', 'en')
            lang = accept.split(',')[0].split('-')[0]  # 'ne' or 'en'
        ctx['lang'] = lang
        return ctx

class ActivitiesViewSet(LanguageContextMixin, ReadOnlyModelViewSet):
    queryset = Activities.objects.all()
    serializer_class = ActivitiesSerializer

class UniformedAndServiceBaseActivitiesViewSet(LanguageContextMixin, ReadOnlyModelViewSet):
    queryset = UniformedAndServiceBaseActivities.objects.all()
    serializer_class = UniformedAndServiceBaseActivitiesSerializer

class SportsAchievementsViewSet(LanguageContextMixin, ReadOnlyModelViewSet):
    queryset = SportsAchievements.objects.all()
    serializer_class = SportsAchievementsSerializer

class SchoolCaptainViewSet(LanguageContextMixin, ReadOnlyModelViewSet):
    queryset = SchoolCaptain.objects.all()
    serializer_class = SchoolCaptainSerializer

class ClubsAndHouseCaptainViewSet(LanguageContextMixin, ReadOnlyModelViewSet):
    queryset = ClubsAndHouseCaptain.objects.all()
    serializer_class = ClubsAndHouseCaptainSerializer

# class FacilityViewSet(LanguageContextMixin, ReadOnlyModelViewSet):
#     queryset = Facility.objects.all()
#     serializer_class = FacilitySerializer


# class FeatureFacilityViewSet(viewsets.ModelViewSet):
#     queryset = FeatureFacility.objects.all()
#     serializer_class = FeatureFacilitySerializer


# class FeatureFacilityDescriptionViewSet(viewsets.ModelViewSet):
#     queryset = FeatureFacilityDescription.objects.all()
#     serializer_class = FeatureFacilityDescriptionSerializer

class StudentLifeFacilityAPIView(APIView):
    def get(self, request):

        facilities = Facility.objects.all()

        feature_facilities = (
            FeatureFacility.objects
            .prefetch_related("descriptions")
            .all()
        )

        facility_data = FacilitySerializer(
            facilities,
            many=True
        ).data

        feature_facility_data = FeatureFacilitySerializer(
            feature_facilities,
            many=True
        ).data

        return Response({
            "facilities": facility_data,
            "feature_facilities": feature_facility_data,
        })
class CommunityProgramViewSet(LanguageContextMixin, ReadOnlyModelViewSet):
    queryset = CommunityProgram.objects.all()
    serializer_class = CommunityProgramSerializer