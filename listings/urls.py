from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('listing/<int:pk>/', views.listing_detail, name='listing_detail'),
    path('sell/', views.listing_create, name='listing_create'),
    path('listing/<int:pk>/edit/', views.listing_edit, name='listing_edit'),
    path('listing/<int:pk>/delete/', views.listing_delete, name='listing_delete'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('favorites/', views.favorites, name='favorites'),
]
