from django.urls import path
from .views import ResultFilterOptionsView, ResultSearchView, ResultVisibilityView

urlpatterns = [
    path('search/', ResultSearchView.as_view()),
    path('options/', ResultFilterOptionsView.as_view()),
    path('status/', ResultVisibilityView.as_view()),
]
