"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from accounts.views import InternshipRequestListCreateView, InternshipRequestDetailView
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('internships.urls')),
    path('', include('accounts.urls')),
        path('api/v1/internships/', InternshipRequestListCreateView.as_view(), name='internship-list-create'),
    path('api/v1/internships/<int:pk>/', InternshipRequestDetailView.as_view(), name='internship-detail'),
    path('api-auth/', include('rest_framework.urls')),
]