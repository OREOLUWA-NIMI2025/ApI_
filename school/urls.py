"""
URL configuration for school project.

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
from students.views import list_students, retrieve_student, update_student, create_student, delete_student, create_course,list_courses,retrieve_courses, delete_courses, update_courses

urlpatterns = [
    path('admin/', admin.site.urls),
    path('all/', list_students, name="list-students"),
    path('second/', list_courses, name="list-courses"),
    path('create/', create_student, name="create-student"),
    path('create2/',create_course, name="create-course"),
    path("delete/<int:id>/", delete_student, name="delete-student"),
    path('delete2/<int:id>/',delete_courses, name="delete-courses"),
    path('all/<int:id>/update/', update_student, name= "update-student" ),
    path('second/<int:id>/update/', update_courses, name="update-courses"),
    path('second/<int:id>/', retrieve_courses, name="retrieve-courses"),
    path('all/<int:id>/', retrieve_student, name="retrieve-student")
]
