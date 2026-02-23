"""
URL configuration for ticket project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from namith import views
# from namith.views import namith_detail, namith_list, index
# from namith.views import namith_list, namith_detail
urlpatterns = [
    path('admin/', admin.site.urls),
    path('namiths/', views.namith_list),
    path('namiths/<int:id>/', views.namith_detail),
    path('namiths/index/', views.index, name='home'),
    path('namiths/detail/<int:id>/', views.detail, name='detail'),
    path('namiths/edit/<int:id>/', views.edit, name='edit'),
    path('namiths/delete/<int:id>/', views.delete, name='delete'),
]
