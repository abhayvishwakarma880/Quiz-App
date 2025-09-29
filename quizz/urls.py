"""
URL configuration for quizz project.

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
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('studentcode/', views.studentcode),
    path('loginn/', views.loginn),
    path('admin_login/', views.admin_login),
    path('admin_dashboard/', views.admin_dashboard),
    path('studentdash/', views.studentdash),
    path('question_set/', views.question_set),
    path('setQ/', views.setQ),
    path('question_code/', views.question_code),
    path('question_show/', views.question_show),
    path('deleteD/<int:id>', views.deleteD),
    path('editQ/<int:id>', views.editQ),
    path('updateQ/', views.updateQ),
    path('logoutt/', views.logoutt),
    path('deleteS/<int:id>', views.deleteS),
    path('editS/<int:id>', views.editS),
    path('updateS/', views.updateS),
    path('examtest/', views.examtest),
    path('submit/', views.submit),
    path('exaplog/', views.exaplog),
    path('result/', views.result),
    path('resultdash/<int:id>', views.resultdash),
    path('examcode/', views.examcode),
    path('setcode/', views.setcode),
    path('deleteExam/<int:id>', views.deleteExam),
    # path('submit_answers/', views.submit_answers),
]
