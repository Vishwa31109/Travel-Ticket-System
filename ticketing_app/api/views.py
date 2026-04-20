"""
REST API Views for ticketing_platform.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q, Avg
from ticketing_app.models import (
    TransportCompany, Route, Schedule, Seat, Booking,
    Payment, Review, PromotionalOffer, UserProfile
)
from .serializers import (
    TransportCompanySerializer, RouteSerializer, ScheduleSerializer,
    SeatSerializer, BookingSerializer, PaymentSerializer, ReviewSerializer,
    PromotionalOfferSerializer, UserProfileSerializer
)


class TransportCompanyViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for transport companies."""
    queryset = TransportCompany.objects.filter(is_verified=True)
    serializer_class = TransportCompanySerializer
    permission_classes = [AllowAny]
    filterset_fields = ['category', 'is_verified']
    search_fields = ['name', 'description']
    ordering_fields = ['rating', 'created_at']

    @action(detail=True, methods=['get'])
    def routes(self, request, pk=None):
        """Get all routes for a company."""
        company = self.get_object()
        routes = company.routes.filter(is_active=True)
        serializer = RouteSerializer(routes, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def reviews(self, request, pk=None):
        """Get all reviews for a company."""
        company = self.get_object()
        reviews = Review.objects.filter(company=company)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)


class RouteViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for routes."""
    queryset = Route.objects.filter(is_active=True, available_seats__gt=0)
    serializer_class = RouteSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['company', 'departure_city', 'arrival_city']
    search_fields = ['departure_city', 'arrival_city', 'vehicle_type']

    @action(detail=True, methods=['get'])
    def schedules(self, request, pk=None):
        """Get all schedules for a route."""
        route = self.get_object()
        schedules = route.schedules.filter(status__in=['scheduled', 'ongoing'])
        serializer = ScheduleSerializer(schedules, many=True)
        return Response(serializer.data)


class ScheduleViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for schedules."""
    queryset = Schedule.objects.filter(status__in=['scheduled', 'ongoing'])
    serializer_class = ScheduleSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['route', 'departure_date', 'status']

    @action(detail=True, methods=['get'])
    def available_seats(self, request, pk=None):
        """Get available seats for a schedule."""
        schedule = self.get_object()
        seats = schedule.seats.filter(status='available')
        serializer = SeatSerializer(seats, many=True)
        return Response(serializer.data)


class BookingViewSet(viewsets.ModelViewSet):
    """API endpoint for bookings."""
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Get only user's own bookings."""
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """Create a booking for the authenticated user."""
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel a booking."""
        booking = self.get_object()
        if booking.user != request.user:
            return Response({'detail': 'Not authorized'}, status=status.HTTP_403_FORBIDDEN)
        
        if booking.status == 'cancelled':
            return Response({'detail': 'Booking already cancelled'}, status=status.HTTP_400_BAD_REQUEST)
        
        booking.status = 'cancelled'
        booking.save()
        
        # Release seats
        for seat in booking.seats.all():
            seat.status = 'available'
            seat.save()
        
        return Response({'detail': 'Booking cancelled successfully'})


class ReviewViewSet(viewsets.ModelViewSet):
    """API endpoint for reviews."""
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Get all reviews or filter by company."""
        queryset = Review.objects.all()
        company_id = self.request.query_params.get('company', None)
        if company_id:
            queryset = queryset.filter(company_id=company_id)
        return queryset

    def perform_create(self, serializer):
        """Create a review for the authenticated user."""
        serializer.save(user=self.request.user)


class PromotionalOfferViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for promotional offers."""
    queryset = PromotionalOffer.objects.filter(is_active=True)
    serializer_class = PromotionalOfferSerializer
    permission_classes = [AllowAny]

    @action(detail=False, methods=['get'])
    def validate_code(self, request):
        """Validate a promotional code."""
        code = request.query_params.get('code', '')
        try:
            offer = PromotionalOffer.objects.get(code=code, is_active=True)
            return Response({
                'valid': True,
                'data': PromotionalOfferSerializer(offer).data
            })
        except PromotionalOffer.DoesNotExist:
            return Response({'valid': False}, status=status.HTTP_400_BAD_REQUEST)


class UserProfileViewSet(viewsets.ModelViewSet):
    """API endpoint for user profiles."""
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Get only the authenticated user's profile."""
        return UserProfile.objects.filter(user=self.request.user)

    def get_object(self):
        """Get or create the user's profile."""
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile
