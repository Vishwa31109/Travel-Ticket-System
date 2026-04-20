"""
URL configuration for API endpoints.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TransportCompanyViewSet, RouteViewSet, ScheduleViewSet,
    BookingViewSet, ReviewViewSet, PromotionalOfferViewSet,
    UserProfileViewSet
)

router = DefaultRouter()
router.register(r'companies', TransportCompanyViewSet)
router.register(r'routes', RouteViewSet)
router.register(r'schedules', ScheduleViewSet)
router.register(r'bookings', BookingViewSet, basename='booking')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'offers', PromotionalOfferViewSet)
router.register(r'profile', UserProfileViewSet, basename='profile')

urlpatterns = [
    path('', include(router.urls)),
]
