
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers
from .views import HeroImageViewSet, HeroNoticesViewSet, HighAchieverViewSet, NoticesViewSet, PopUpNoticeViewSet


router = routers.DefaultRouter()
router.register(r'hero-image', HeroImageViewSet, basename='heroimage')
router.register(r'notices', NoticesViewSet, basename='notices')
router.register(r'hero-notices', HeroNoticesViewSet, basename='heronotices')
router.register(r"high-achievers", HighAchieverViewSet, basename="high-achievers")
router.register(r"popup-notice", PopUpNoticeViewSet, basename="popup-notice")
urlpatterns = [
    
    path('', include(router.urls)),  # All ViewSets under /api/
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)