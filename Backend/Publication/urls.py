from django.urls import path
from .views import (
    SchoolPublicationList,
    SchoolPublicationDetail,
    TeacherPublicationList,
    TeacherPublicationDetail,
    StudentPublicationList,
    StudentPublicationDetail,
)

urlpatterns = [

    # School
    path('school-publications/', SchoolPublicationList.as_view()),
    path('school-publications/<int:pk>/', SchoolPublicationDetail.as_view()),

    # Teacher
    path('teacher-publications/', TeacherPublicationList.as_view()),
    path('teacher-publications/<int:pk>/', TeacherPublicationDetail.as_view()),

    # Student
    path('student-publications/', StudentPublicationList.as_view()),
    path('student-publications/<int:pk>/', StudentPublicationDetail.as_view()),
]