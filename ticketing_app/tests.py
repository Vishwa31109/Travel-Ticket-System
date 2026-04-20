"""
Test configuration for ticketing_app.
"""

from django.test import TestCase
from django.contrib.auth.models import User
from .models import TransportCompany, Route, Schedule, Booking


class TransportCompanyTestCase(TestCase):
    def setUp(self):
        self.company = TransportCompany.objects.create(
            name="Test Bus Company",
            category="bus",
            description="A test bus company",
            email="test@example.com",
            phone="1234567890",
        )

    def test_company_creation(self):
        self.assertTrue(isinstance(self.company, TransportCompany))
        self.assertEqual(str(self.company), self.company.name)


class BookingTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.company = TransportCompany.objects.create(
            name="Test Company",
            category="bus",
            description="Test",
            email="company@example.com",
            phone="1234567890",
        )
        self.route = Route.objects.create(
            company=self.company,
            departure_city="New York",
            arrival_city="Boston",
            departure_time="10:00",
            arrival_time="14:00",
            distance=215,
            duration=240,
            price_per_seat=50,
            total_seats=40,
            available_seats=40,
            vehicle_type="Coach",
            amenities="WiFi, Power outlets",
        )

    def test_booking_creation(self):
        schedule = Schedule.objects.create(
            route=self.route,
            departure_date="2024-12-25",
            available_seats=40,
        )
        booking = Booking.objects.create(
            user=self.user,
            schedule=schedule,
            passenger_name="John Doe",
            passenger_email="john@example.com",
            passenger_phone="1234567890",
            total_price=50,
        )
        self.assertTrue(isinstance(booking, Booking))
        self.assertEqual(booking.user, self.user)
