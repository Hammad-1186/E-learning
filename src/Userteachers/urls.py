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

from Userteachers.views import Studentteacher_list, Userteacher_list, send_email_to_teacher, user_submitted_teachers

urlpatterns = [
    path('read/', Userteacher_list, name='Userteacher_list'),
    path('user-submitted-teachers/', user_submitted_teachers, name='user_submitted_teachers'),
    path('Studentread/', Studentteacher_list, name='Studentteacher_list'),
    path('send-email/<int:teacher_id>/',send_email_to_teacher, name='send_email_to_teacher'),


]
