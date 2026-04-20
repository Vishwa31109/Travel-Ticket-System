"""
URL configuration for ticketing_app.
"""

from django.urls import path
from . import views

urlpatterns = [
    # Home and search
    path('', views.home, name='home'),
    path('search/', views.search_routes, name='search_routes'),
    path('route/<uuid:route_id>/', views.route_detail, name='route_detail'),
    
    # Booking flow
    path('select-seats/<uuid:schedule_id>/', views.select_seats, name='select_seats'),
    path('passenger-details/<uuid:schedule_id>/', views.passenger_details, name='passenger_details'),
    path('payment/<uuid:schedule_id>/', views.payment, name='payment'),
    path('confirm-booking/<uuid:schedule_id>/', views.confirm_booking, name='confirm_booking'),
    path('booking-confirmation/<uuid:booking_id>/', views.booking_confirmation, name='booking_confirmation'),
    
    # My bookings
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<uuid:booking_id>/', views.cancel_booking, name='cancel_booking'),
    
    # Reviews
    path('review/<uuid:company_id>/', views.add_review, name='add_review'),
    
    # Companies
    path('companies/', views.company_list, name='company_list'),
    path('company/<uuid:company_id>/', views.company_detail, name='company_detail'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.user_profile, name='user_profile'),
]
