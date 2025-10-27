from django.contrib import admin
from django.urls import path, include
from Information_System import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Information_System.urls')),  # 👈 Add this line
    path('', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),

]
