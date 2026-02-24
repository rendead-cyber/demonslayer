from django.urls import path
from meapp import views

urlpatterns=[
    path('',views.home,name='my_home')
]