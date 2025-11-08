from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('run-tasks/', views.run_tasks, name='run_tasks'),

]
