from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_user),
    path('profile/<str:username>/', views.get_user),
    path('', views.get_all_users),
    path('update/<str:username>', views.update_user),
]