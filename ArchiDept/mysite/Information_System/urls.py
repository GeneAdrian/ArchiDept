from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('individual/', views.individual_page, name='individual'),
    path('integration/', views.integration_page, name='integration'),
    path('overall/', views.overall_page, name='overall'),
]
