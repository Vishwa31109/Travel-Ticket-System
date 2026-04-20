"""
REST API Serializers for ticketing_platform.
"""

from rest_framework import serializers
from ticketing_app.models import (
    TransportCompany, Route, Schedule, Seat, Booking,
    Payment, Review, PromotionalOffer, UserProfile
)
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = ['user', 'phone', 'date_of_birth', 'address', 'city', 'state', 'postal_code', 'country']


class TransportCompanySerializer(serializers.ModelSerializer):
    avg_rating = serializers.SerializerMethodField()
    routes_count = serializers.SerializerMethodField()

    class Meta:
        model = TransportCompany
        fields = ['id', 'name', 'category', 'description', 'email', 'phone', 'website',
                  'rating', 'avg_rating', 'is_verified', 'routes_count', 'created_at']

    def get_avg_rating(self, obj):
        reviews = Review.objects.filter(company=obj)
        if reviews.exists():
            return sum(r.rating for r in reviews) / len(reviews)
        return 0

    def get_routes_count(self, obj):
        return obj.routes.count()


class RouteSerializer(serializers.ModelSerializer):
    company = TransportCompanySerializer(read_only=True)
    company_id = serializers.PrimaryKeyRelatedField(
        source='company',
        queryset=TransportCompany.objects.all(),
        write_only=True
    )

    class Meta:
        model = Route
        fields = ['id', 'company', 'company_id', 'departure_city', 'arrival_city',
                  'departure_time', 'arrival_time', 'distance', 'duration',
                  'price_per_seat', 'total_seats', 'available_seats', 'vehicle_type',
                  'amenities', 'is_active', 'created_at']


class ScheduleSerializer(serializers.ModelSerializer):
    route = RouteSerializer(read_only=True)

    class Meta:
        model = Schedule
        fields = ['id', 'route', 'departure_date', 'status', 'available_seats',
                  'frequency', 'created_at']


class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = ['id', 'schedule', 'seat_number', 'status', 'price']


class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user', 'company_name', 'rating', 'title', 'comment', 'created_at']


class BookingSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    seats = SeatSerializer(many=True, read_only=True)
    schedule = ScheduleSerializer(read_only=True)
    payment_details = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = ['id', 'booking_reference', 'user', 'schedule', 'seats',
                  'status', 'payment_status', 'total_price', 'passenger_name',
                  'passenger_email', 'passenger_phone', 'booking_date',
                  'payment_date', 'payment_details']

    def get_payment_details(self, obj):
        try:
            payment = Payment.objects.get(booking=obj)
            return PaymentSerializer(payment).data
        except Payment.DoesNotExist:
            return None


class PaymentSerializer(serializers.ModelSerializer):
    booking_reference = serializers.CharField(source='booking.booking_reference', read_only=True)

    class Meta:
        model = Payment
        fields = ['id', 'booking_reference', 'amount', 'payment_method',
                  'transaction_id', 'status', 'created_at']


class PromotionalOfferSerializer(serializers.ModelSerializer):
    class Meta:
        model = PromotionalOffer
        fields = ['id', 'code', 'description', 'offer_type', 'discount_value',
                  'max_discount', 'min_booking_amount', 'valid_from', 'valid_until',
                  'max_usage', 'usage_count', 'is_active']
