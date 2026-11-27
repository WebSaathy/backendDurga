from django.urls import path
from .views import (
    LearningResourcesListCreate,
    LearningResourcesDetail,
    EvaluationAndGradingListCreate,
    EvaluationAndGradingDetail,
    AcademicViewSet,
    AcademicHeadViewSet,
    AcademicPointViewSet,
)

# Convert viewsets to class-based views using .as_view()
academic_list = AcademicViewSet.as_view({
    'get': 'list',
    'post': 'create'
})
academic_detail = AcademicViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy'
})

head_list = AcademicHeadViewSet.as_view({
    'get': 'list',
    'post': 'create'
})
head_detail = AcademicHeadViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy'
})

point_list = AcademicPointViewSet.as_view({
    'get': 'list',
    'post': 'create'
})
point_detail = AcademicPointViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy'
})


urlpatterns = [
    # Learning Resources
    path('academics/', academic_list, name='academic-list'),
    path('academics/<int:pk>/', academic_detail, name='academic-detail'),

    # Academic Heads
    path('heads/', head_list, name='head-list'),
    path('heads/<int:pk>/', head_detail, name='head-detail'),

    # Academic Points
    path('points/', point_list, name='point-list'),
    path('points/<int:pk>/', point_detail, name='point-detail'),
    path('learning-resources/', LearningResourcesListCreate.as_view()),
    path('learning-resources/<int:pk>/', LearningResourcesDetail.as_view()),

    # Evaluation & Grading
    path('evaluation-grading/', EvaluationAndGradingListCreate.as_view()),
    path('evaluation-grading/<int:pk>/', EvaluationAndGradingDetail.as_view()),
]