# from rest_framework.views import APIView
# from rest_framework.response import Response

# from .models import NewsAndEvents
# from .serializers import NewsAndEventsSerializer

# class NewsAndEventsList(APIView):
#     def get(self, request):
#         news = NewsAndEvents.objects.all()
#         serializer = NewsAndEventsSerializer(news, many=True)
#         return Response(serializer.data)



from rest_framework import viewsets, permissions, parsers, status
from rest_framework.response import Response
from django.db import transaction

from .models import (
    Notice,
    LatestUpdate,
    NewsAndEvents,
    NewsAndEventsParagraph,
    AcademicCalendar,
    BusRoute,
    GalleryYear, Gallery,
)
from .serializers import (
    NoticeSerializer,
    LatestUpdateSerializer,
    NewsAndEventsSerializer,
    NewsAndEventsParagraphSerializer,
    AcademicCalendarSerializer,
    BusRouteSerializer,
    GalleryYearsSerializer, GallerySerializer
    
)

from rest_framework import generics
class DefaultParserMixin:
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]


class BaseViewSet(DefaultParserMixin, viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class NoticeViewSet(BaseViewSet):
    queryset = Notice.objects.all().order_by("-created_at")
    serializer_class = NoticeSerializer
    lookup_field = "id"


class LatestUpdateViewSet(BaseViewSet):
    queryset = LatestUpdate.objects.all().order_by("-created_at")
    serializer_class = LatestUpdateSerializer


class NewsAndEventsViewSet(BaseViewSet):
    queryset = NewsAndEvents.objects.all().order_by("-created_at")
    serializer_class = NewsAndEventsSerializer
    lookup_field = "id"
    # wrapped in transaction so nested create/update is atomic
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)


class NewsAndEventsParagraphViewSet(BaseViewSet):
    """
    Optional: expose paragraphs directly if you need CRUD on them separately.
    """
    queryset = NewsAndEventsParagraph.objects.all().order_by("order")
    serializer_class = NewsAndEventsParagraphSerializer


class AcademicCalendarViewSet(BaseViewSet):
    queryset = AcademicCalendar.objects.all().order_by("id")
    serializer_class = AcademicCalendarSerializer


class BusRouteViewSet(BaseViewSet):
    queryset = BusRoute.objects.all().order_by("route_area_en")
    serializer_class = BusRouteSerializer
    
 # =========================
# 📸 Gallery Years
# =========================
class GalleryYearsViewSet(viewsets.ModelViewSet):
    queryset = GalleryYear.objects.all().order_by("-year_en")
    serializer_class = GalleryYearsSerializer


# =========================
# 🖼️ Gallery
# =========================
class GalleryViewSet(viewsets.ModelViewSet):
    queryset = Gallery.objects.all().order_by("-uploaded_at")
    serializer_class = GallerySerializer

    # 🔥 FILTERING (important part)
    def get_queryset(self):
        queryset = super().get_queryset()

        # filter by year
        year_id = self.request.query_params.get("year")
        if year_id:
            queryset = queryset.filter(gallery_year_id=year_id)

        # filter event images
        is_event = self.request.query_params.get("is_event")
        if is_event is not None:
            queryset = queryset.filter(is_event=is_event.lower() == "true")

        return queryset