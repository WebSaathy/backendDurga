# from rest_framework.viewsets import ReadOnlyModelViewSet
# from .models import (
#     Introduction,
#     PrincipleMessage,
#     ChairPersonMessage,
#     Principal,
#     VicePrincipal,
#     HistoryYear,
#     HistoryEvent,
# )
# from .serializers import (
#     IntroductionSerializer,
#     PrincipleMessageSerializer,
#     ChairPersonMessageSerializer,
#     PrincipalSerializer,
#     VicePrincipalSerializer,
  
# )


# class IntroductionViewSet(ReadOnlyModelViewSet):
#     queryset = Introduction.objects.all()
#     serializer_class = IntroductionSerializer


# class PrincipleMessageViewSet(ReadOnlyModelViewSet):
#     queryset = PrincipleMessage.objects.all()
#     serializer_class = PrincipleMessageSerializer


# class ChairPersonMessageViewSet(ReadOnlyModelViewSet):
#     queryset = ChairPersonMessage.objects.all()
#     serializer_class = ChairPersonMessageSerializer


# class PrincipalViewSet(ReadOnlyModelViewSet):
#     queryset = Principal.objects.all()
#     serializer_class = PrincipalSerializer


# class VicePrincipalViewSet(ReadOnlyModelViewSet):
#     queryset = VicePrincipal.objects.all()
#     serializer_class = VicePrincipalSerializer

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from django.db.models import Prefetch

# from .models import HistoryYear, HistoryEvent
# from .serializers import HistoryGroupedSerializer


# class HistoryTimelineView(APIView):

#     def get(self, request):
#         queryset = HistoryYear.objects.prefetch_related(
#             Prefetch("events", queryset=HistoryEvent.objects.order_by("id"))
#         ).order_by("Year_en")

#         serializer = HistoryGroupedSerializer(queryset, many=True)
#         return Response(serializer.data)


# views.py

from django.db.models import Prefetch
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import (
    Faculty,
    Introduction,
    # PrincipleMessage,
    # ChairPersonMessage,
    Principal,
    Team,
    VicePrincipal,
    HistoryYear,
    HistoryEvent,
)

from .serializers import (
    FacultySerializer,
    IntroductionSerializer,
    # PrincipleMessageSerializer,
    # ChairPersonMessageSerializer,
    PrincipalSerializer,
    TeamSerializer,
    VicePrincipalSerializer,
    HistoryGroupedSerializer,
)


class IntroductionView(APIView):
    def get(self, request):
        queryset = Introduction.objects.all()
        serializer = IntroductionSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# class PrincipleMessageView(APIView):
#     def get(self, request):
#         queryset = PrincipleMessage.objects.all()
#         serializer = PrincipleMessageSerializer(queryset, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)


# class ChairPersonMessageView(APIView):
#     def get(self, request):
#         queryset = ChairPersonMessage.objects.all()
#         serializer = ChairPersonMessageSerializer(queryset, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)


class PrincipalView(APIView):
    def get(self, request):
        queryset = Principal.objects.all()
        serializer = PrincipalSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class VicePrincipalView(APIView):
    def get(self, request):
        queryset = VicePrincipal.objects.all()
        serializer = VicePrincipalSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class HistoryTimelineView(APIView):
    def get(self, request):
        queryset = HistoryYear.objects.prefetch_related(
            Prefetch(
                "events",
                queryset=HistoryEvent.objects.order_by("id")
            )
        ).order_by("Year_en")

        serializer = HistoryGroupedSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
class FacultyViewSet(ReadOnlyModelViewSet):
    queryset = Faculty.objects.all().order_by("order")
    serializer_class = FacultySerializer


class TeamViewSet(ReadOnlyModelViewSet):
    queryset = Team.objects.all().order_by("order", "name_en")
    serializer_class = TeamSerializer            