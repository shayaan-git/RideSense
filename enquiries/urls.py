from django.urls import path
from . import views

urlpatterns = [
    path('listing/<int:listing_id>/enquiry/', views.send_enquiry, name='send_enquiry'),
    path('listing/<int:listing_id>/favorite/', views.toggle_favorite, name='toggle_favorite'),
]
