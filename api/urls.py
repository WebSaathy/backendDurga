# from django.urls import path
# from .views import NewsAndEventsList

# urlpatterns = [
#     path('news/', NewsAndEventsList.as_view(), name='news-list'),
# ]


from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    NoticeViewSet,
    LatestUpdateViewSet,
    NewsAndEventsViewSet,
    NewsAndEventsParagraphViewSet,
    AcademicCalendarViewSet,
    BusRouteViewSet,
    GalleryViewSet,
    GalleryYearsViewSet

)

router = DefaultRouter()
router.register(r"notices", NoticeViewSet, basename="notice")
router.register(r"notices/<int:id>/",NoticeViewSet,basename="DetailNotice")
router.register(r"latest-updates", LatestUpdateViewSet, basename="latestupdate")
router.register(r"news-events", NewsAndEventsViewSet, basename="newsandevents")
router.register(r"news-events/<int:id>", NewsAndEventsViewSet, basename="Detail")
# optional direct access to paragraph objects:
router.register(r"news-paragraphs", NewsAndEventsParagraphViewSet, basename="newsparagraph")
router.register(r"academic-calendars", AcademicCalendarViewSet, basename="academiccalendar")
router.register(r"bus-routes", BusRouteViewSet, basename="busroute")
router.register(r"gallery-years", GalleryYearsViewSet, basename="galleryyears")
router.register(r"gallery", GalleryViewSet, basename="gallery")

urlpatterns = [
    path("Notices/", include(router.urls)),
#     path("gallery/years/", GalleryYearsListView.as_view(), name="gallery-years"),
#     path("gallery/", GalleryListView.as_view(), name="gallery-list"),
#     path("gallery/events/", EventGalleryListView.as_view(), name="gallery-events"),
#     path("gallery/year/<int:year_id>/", GalleryByYearView.as_view(), name="gallery-by-year"),
]