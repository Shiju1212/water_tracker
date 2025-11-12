from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),            
    path('signup/', views.signup_user, name='signup'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('add/', views.add_water, name='add_water'),
    path('logs/', views.list_logs, name='list_logs'),
    path('logs/<int:pk>/edit/', views.edit_log, name='edit_log'),
    path('logs/<int:pk>/delete/', views.delete_log, name='delete_log'),
    path('diff/', views.intake_differ, name='intake_differ'),
]

