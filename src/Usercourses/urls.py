"""
URL configuration for src project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path

from Usercourses.views import Studentcourse_list, Usercourse_list, delete_registered_course, register_course, registered_courses, user_submitted_courses




urlpatterns = [
        

    path('read/', Usercourse_list, name='Usercourse_list'),
    path('user-submitted-courses/', user_submitted_courses, name='user_submitted_courses'),

    path('Studentread/', Studentcourse_list, name='Studentcourse_list'),


    path('register-course/<int:course_id>/', register_course, name='register_course'),
    path('registered-courses/', registered_courses, name='registered_courses'),

    path('delete-course/<int:course_id>/', delete_registered_course, name='delete_registered_course'),

    
]
