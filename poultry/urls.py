from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    
    path('dashboard/', views.dashboard, name='dashboard'),
    #path('health-records/', views.health_record_list, name='health_record_list'),
    #path('add_health_records/', views.add_health_records, name='add_health_records'),
    #path('health_records/edit/<int:pk>/', views.edit_health_record, name='edit_health_record'),

    path('flocks/', views.flock_list, name='flock_list'),
    #path('flocks/<int:pk>/', views.flock_detail, name='flock_detail'),
    path('flocks/add/', views.flock_form, name='flock_form'),

    #path('eggs/', views.egg_collection_list, name='egg_collection_list'),
    #path('eggs/add/', views.add_egg_collection, name='add_egg_collection'),
    #path('egg-collection/edit/<int:pk>/', views.edit_egg_collection, name='edit_egg_collection'),
    #path('eggs/delete/<int:pk>/', views.delete_egg_collection, name='delete_egg_collection'),
    #path('reports/', views.reports, name='reports'),
    
]