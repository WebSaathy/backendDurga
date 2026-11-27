from django.urls import path


from .views import Trophies,ClassList, YearsList,AchievementsList

urlpatterns = [
    path('achievements/', AchievementsList.as_view(), name='achievements-list'),
    path('years/', YearsList.as_view(), name='years-list'),
    path('class/', ClassList.as_view(), name='class-list'),
     path('Trophies/', Trophies.as_view(), name='Trophies-list'),
]
