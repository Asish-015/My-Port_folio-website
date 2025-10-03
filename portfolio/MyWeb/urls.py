from django.contrib import admin
from django.urls import path
from MyWeb import views

urlpatterns=[
    path('',views.home),
    path('about/',views.about),
    path('contact/',views.contacts),
    path('project/',views.projects)
]