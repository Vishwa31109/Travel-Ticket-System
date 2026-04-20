"""
Django admin configuration for ticketing_app.
"""

from django.contrib import admin
from django.utils.html import format_html
from .models import (
    TransportCompany, Route, Schedule, Seat, Booking, 
    Payment, Review, PromotionalOffer, UserProfile
)


@admin.register(TransportCompany)
class TransportCompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'rating', 'is_verified', 'created_at')
    list_filter = ('category', 'is_verified', 'created_at')
    search_fields = ('name', 'email', 'phone')
    readonly_fields = ('id', 'created_at', 'updated_at')
    fieldsets = (
        ('Company Information', {
            'fields': ('id', 'name', 'category', 'description', 'logo', 'rating')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'website')
        }),
        ('Verification & Status', {
            'fields': ('is_verified',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('get_route_display', 'company', 'price_per_seat', 'available_seats', 'is_active')
    list_filter = ('is_active', 'company', 'vehicle_type', 'created_at')
    search_fields = ('departure_city', 'arrival_city', 'company__name')
    readonly_fields = ('id', 'created_at', 'updated_at')
    
    def get_route_display(self, obj):
        return f"{obj.departure_city} → {obj.arrival_city}"
    get_route_display.short_description = 'Route'


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('route', 'departure_date', 'status', 'available_seats')
    list_filter = ('status', 'frequency', 'departure_date')
    search_fields = ('route__departure_city', 'route__arrival_city')
    readonly_fields = ('id', 'created_at', 'updated_at')


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('seat_number', 'schedule', 'get_status_colored', 'price')
    list_filter = ('status', 'schedule__departure_date')
    search_fields = ('seat_number', 'schedule__route__departure_city')
    readonly_fields = ('id', 'created_at', 'updated_at')
    
    def get_status_colored(self, obj):
        colors = {
            'available': 'green',
            'booked': 'red',
            'reserved': 'orange',
        }
        return format_html(
            '<span style="color: {};">{}</span>',
            colors.get(obj.status, 'black'),
            obj.get_status_display()
        )
    get_status_colored.short_description = 'Status'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_reference', 'user', 'passenger_name', 'get_status_colored', 'payment_status', 'total_price')
    list_filter = ('status', 'payment_status', 'booking_date')
    search_fields = ('booking_reference', 'user__email', 'passenger_email')
    readonly_fields = ('id', 'booking_reference', 'created_at', 'updated_at')
    fieldsets = (
        ('Booking Information', {
            'fields': ('id', 'booking_reference', 'status', 'schedule', 'seats')
        }),
        ('Passenger Information', {
            'fields': ('user', 'passenger_name', 'passenger_email', 'passenger_phone')
        }),
        ('Payment', {
            'fields': ('total_price', 'payment_status', 'payment_date')
        }),
        ('Additional Details', {
            'fields': ('special_requests',)
        }),
        ('Timestamps', {
            'fields': ('booking_date', 'cancellation_date', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_status_colored(self, obj):
        colors = {
            'pending': 'orange',
            'confirmed': 'green',
            'cancelled': 'red',
            'completed': 'blue',
        }
        return format_html(
            '<span style="color: {};">{}</span>',
            colors.get(obj.status, 'black'),
            obj.get_status_display()
        )
    get_status_colored.short_description = 'Status'


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'booking', 'amount', 'payment_method', 'get_status_colored')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('transaction_id', 'booking__booking_reference')
    readonly_fields = ('id', 'transaction_id', 'created_at', 'updated_at', 'gateway_response')
    
    def get_status_colored(self, obj):
        colors = {
            'pending': 'orange',
            'successful': 'green',
            'failed': 'red',
        }
        return format_html(
            '<span style="color: {};">{}</span>',
            colors.get(obj.status, 'black'),
            obj.get_status_display()
        )
    get_status_colored.short_description = 'Status'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'company', 'rating', 'title', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('user__email', 'company__name', 'title')
    readonly_fields = ('id', 'created_at', 'updated_at')


@admin.register(PromotionalOffer)
class PromotionalOfferAdmin(admin.ModelAdmin):
    list_display = ('code', 'offer_type', 'discount_value', 'is_active', 'valid_until', 'usage_count')
    list_filter = ('is_active', 'offer_type', 'valid_from', 'valid_until')
    search_fields = ('code', 'description')
    readonly_fields = ('id', 'usage_count', 'created_at', 'updated_at')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'city', 'country', 'notifications_enabled')
    list_filter = ('country', 'city', 'notifications_enabled')
    search_fields = ('user__email', 'phone', 'city')
    readonly_fields = ('id', 'created_at', 'updated_at')
