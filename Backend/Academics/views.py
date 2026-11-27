from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import AllowAny
from rest_framework import status
from .models import LearningResources,  Evaluation_And_Grading,AcademicPrograms, AcademicHead, AcademicPoint
from .serializers import (
    LearningResourcesSerializer,
    EvaluationAndGradingSerializer,
    AcademicSerializer, AcademicHeadSerializer, AcademicPointSerializer
)


class LearningResourcesListCreate(APIView):

    def get(self, request):
        resources = LearningResources.objects.all()
        serializer = LearningResourcesSerializer(resources, many=True)
        return Response(serializer.data)

class LearningResourcesDetail(APIView):

    def get_object(self, pk):
        try:
            return LearningResources.objects.get(pk=pk)
        except LearningResources.DoesNotExist:
            return None

    def get(self, request, pk):
        resource = self.get_object(pk)
        if not resource:
            return Response({"error": "Not found"}, status=404)

        serializer = LearningResourcesSerializer(resource)
        return Response(serializer.data)

  
class EvaluationAndGradingListCreate(APIView):

    def get(self, request):
        items =  Evaluation_And_Grading.objects.all()
        serializer = EvaluationAndGradingSerializer(items, many=True)
        return Response(serializer.data)

   
   
class EvaluationAndGradingDetail(APIView):

    def get_object(self, pk):
        try:
            return  Evaluation_And_Grading.objects.get(pk=pk)
        except  Evaluation_And_Grading.DoesNotExist:
            return None

    def get(self, request, pk):
        item = self.get_object(pk)
        if not item:
            return Response({"error": "Not found"}, status=404)

        serializer = EvaluationAndGradingSerializer(item)
        return Response(serializer.data)

 
class AcademicViewSet(viewsets.ModelViewSet):
    """
    /api/academics/
    Returns Academic with nested heads -> points (both EN and NE included).
    Accepts multipart/form-data for image uploads.
    """
    queryset = AcademicPrograms.objects.prefetch_related("heads__points").all()
    serializer_class = AcademicSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    permission_classes = [AllowAny]


class AcademicHeadViewSet(viewsets.ModelViewSet):
    queryset = AcademicHead.objects.prefetch_related("points").all()
    serializer_class = AcademicHeadSerializer
    parser_classes = [JSONParser, FormParser]
    permission_classes = [AllowAny]


class AcademicPointViewSet(viewsets.ModelViewSet):
    queryset = AcademicPoint.objects.all()
    serializer_class = AcademicPointSerializer
    parser_classes = [JSONParser]
    permission_classes = [AllowAny]