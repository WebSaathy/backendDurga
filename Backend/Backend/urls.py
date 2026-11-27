"""
URL configuration for Backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('api/',include('Home.urls')),
    path('api/about/', include('About.urls')),
    path('api/student_life/', include('Student_Life.urls')),
    path('Academics/',include('Academics.urls')),
    path('achievements/',include('Achievements.urls')),
    path('Publication/',include('Publication.urls')),
    path('api/result/', include('Result.urls')),

]
# Serve Media and Static files during development only
if settings.DEBUG:
    # Media Files (uploaded images, PDFs, gallery images)
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )

    # Static Files (CSS, JS, Admin panel CSS, Jazzmin files)
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATIC_ROOT
    )