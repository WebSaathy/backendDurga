
# from django.urls import path
# from .views import ActivitiesViewSet, ClubsAndHouseCaptainList, CommunityProgramList, FacilityList, SchoolCaptainList, SportsAchievementsList, UniformedAndServiceBaseActivitiesList, SportsAchievementsList
# urlpatterns = [
#    path('activities/', ActivitiesViewSet.as_view(), name='activities-list'),
#    path('uniformed-activities/', UniformedAndServiceBaseActivitiesList.as_view(), name='uniformed-activities-list'),
#    path('sports-achievements/', SportsAchievementsList.as_view(), name='sports-achievements-list   '),
#    path('school-captains/', SchoolCaptainList.as_view(), name='school-captains-list'),
#    path('clubs-house-captains/', ClubsAndHouseCaptainList.as_view(), name='clubs-house-captains-list'),
#    path('facilities/', FacilityList.as_view(), name='facilities-list'),
#    path('community-programs/', CommunityProgramList.as_view(), name='community-programs-list'),
    
# ]


# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ActivitiesViewSet,
    UniformedAndServiceBaseActivitiesViewSet,
    SportsAchievementsViewSet,
    SchoolCaptainViewSet,
    ClubsAndHouseCaptainViewSet,
    # FacilityViewSet,
    CommunityProgramViewSet,
    # FeatureFacilityViewSet,
    # FeatureFacilityDescriptionViewSet
     StudentLifeFacilityAPIView,
)

router = DefaultRouter()
router.register(r'activities', ActivitiesViewSet, basename='activities')
router.register(r'uniformed-activities', UniformedAndServiceBaseActivitiesViewSet, basename='uniformed-activities')
router.register(r'sports-achievements', SportsAchievementsViewSet, basename='sports-achievements')
router.register(r'school-captains', SchoolCaptainViewSet, basename='school-captains')
router.register(r'house-captains', ClubsAndHouseCaptainViewSet, basename='house-captains')
# router.register(r'facilities', StudentLifeFacilityAPIView, basename='facilities')
# router.register(r"feature-facilities", FeatureFacilityViewSet, basename="feature-facilities")
# router.register(r"feature-descriptions", FeatureFacilityDescriptionViewSet, basename="feature-descriptions")

router.register(r'community-programs', CommunityProgramViewSet, basename='community-programs')

urlpatterns = [
    path('', include(router.urls)),
    path(
        'student-life-facilities/',
        StudentLifeFacilityAPIView.as_view(),
        name='student-life-facilities'
    ),
]