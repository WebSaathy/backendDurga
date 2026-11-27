from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework import viewsets
from .models import HeroImage, Notices, HeroNotices,HighAchiever, PopUpNotice
from .serializers import HeroImageSerializer, NoticesSerializer, HeroNoticesSerializer,HighAchieverSerializer, PopUpNoticeSerializer


class HeroImageViewSet(viewsets.ModelViewSet):
    queryset = HeroImage.objects.all()
    serializer_class = HeroImageSerializer  # **not "serializers_class"**

class NoticesViewSet(viewsets.ModelViewSet):
    queryset = Notices.objects.all()
    serializer_class = NoticesSerializer  # **not "serializers_class"**
    
    
class HeroNoticesViewSet(viewsets.ModelViewSet):
    queryset = HeroNotices.objects.all()
    serializer_class = HeroNoticesSerializer  # **not "serializers_class"**
    
class HighAchieverViewSet(viewsets.ModelViewSet):
    queryset = HighAchiever.objects.all().order_by("-gpa")
    serializer_class = HighAchieverSerializer
    
    
class PopUpNoticeViewSet(ReadOnlyModelViewSet):
    queryset = PopUpNotice.objects.all()
    serializer_class = PopUpNoticeSerializer

    def get_queryset(self):
        # Only return latest (since only one allowed)
        return PopUpNotice.objects.order_by("-created_at")[:1]