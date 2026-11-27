# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import (
#     IntroductionViewSet,
#     PrincipleMessageViewSet,
#     ChairPersonMessageViewSet,
#     PrincipalViewSet,
#     VicePrincipalViewSet,
#     HistoryYearViewSet,
#     HistoryEventViewSet,
# )

# router = DefaultRouter()
# router.register(r"introduction", IntroductionViewSet, basename="introduction")
# router.register(r"principle-message", PrincipleMessageViewSet, basename="principle-message")
# router.register(r"chair-person-message", ChairPersonMessageViewSet, basename="chair-person-message")
# router.register(r"principal", PrincipalViewSet, basename="principal")
# router.register(r"vice-principal", VicePrincipalViewSet, basename="vice-principal")
# router.register(r"history-years", HistoryYearViewSet, basename="history-years")
# router.register(r"history-events", HistoryEventViewSet, basename="history-events")

# urlpatterns = [
#     path("", include(router.urls)),
# ]


# urls.py

from django.urls import include, path

from .views import (
    FacultyViewSet,
    IntroductionView,
    # PrincipleMessageView,
    # ChairPersonMessageView,
    PrincipalView,
    TeamViewSet,
    TeamViewSet,
    VicePrincipalView,
    HistoryTimelineView,
)
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r"faculties", FacultyViewSet, basename="faculty")
router.register(r"team", TeamViewSet, basename="team")

urlpatterns = [
    path("", include(router.urls)),
    path("introduction/", IntroductionView.as_view(), name="introduction"),
    
    # path(
    #     "principle-message/",
    #     PrincipleMessageView.as_view(),
    #     name="principle-message"
    # ),
    
    # path(
    #     "chairperson-message/",
    #     ChairPersonMessageView.as_view(),
    #     name="chairperson-message"
    # ),
    
    path("principal/", PrincipalView.as_view(), name="principal"),
    
    path(
        "vice-principal/",
        VicePrincipalView.as_view(),
        name="vice-principal"
    ),
    
    path(
        "history/",
        HistoryTimelineView.as_view(),
        name="history-timeline"
    ),
   
]