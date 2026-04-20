"""
Scripts for managing the ticketing platform.
"""

from django.core.management.base import BaseCommand
from ticketing_app.models import TransportCompany, Route, Schedule, Seat
from django.utils import timezone
from datetime import timedelta
import random

class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create transport companies
        companies_data = [
            {
                'name': 'Express Travels',
                'category': 'bus',
                'description': 'Leading premium bus service across India',
                'email': 'express@example.com',
                'phone': '9876543210',
            },
            {
                'name': 'Quick Train Services',
                'category': 'train',
                'description': 'Fast and comfortable train travel',
                'email': 'quicktrain@example.com',
                'phone': '8765432109',
            },
            {
                'name': 'SkyWays Airlines',
                'category': 'flight',
                'description': 'Budget-friendly flight services',
                'email': 'skyways@example.com',
                'phone': '7654321098',
            },
        ]

        companies = []
        for company_data in companies_data:
            company, created = TransportCompany.objects.get_or_create(
                name=company_data['name'],
                defaults={
                    'category': company_data['category'],
                    'description': company_data['description'],
                    'email': company_data['email'],
                    'phone': company_data['phone'],
                    'is_verified': True,
                    'rating': random.uniform(3.5, 5.0),
                }
            )
            companies.append(company)
            if created:
                self.stdout.write(f'Created company: {company.name}')

        # Create routes
        routes_data = [
            {'departure': 'Mumbai', 'arrival': 'Delhi', 'dep_time': '08:00', 'arr_time': '20:00', 'distance': 1400},
            {'departure': 'Mumbai', 'arrival': 'Bangalore', 'dep_time': '10:00', 'arr_time': '18:00', 'distance': 1300},
            {'departure': 'Delhi', 'arrival': 'Jaipur', 'dep_time': '06:00', 'arr_time': '09:00', 'distance': 268},
            {'departure': 'Bangalore', 'arrival': 'Chennai', 'dep_time': '14:00', 'arr_time': '19:00', 'distance': 350},
        ]

        routes = []
        for i, route_data in enumerate(routes_data):
            route, created = Route.objects.get_or_create(
                company=companies[i % len(companies)],
                departure_city=route_data['departure'],
                arrival_city=route_data['arrival'],
                defaults={
                    'departure_time': route_data['dep_time'],
                    'arrival_time': route_data['arr_time'],
                    'distance': route_data['distance'],
                    'duration': random.randint(4, 14) * 60,
                    'price_per_seat': random.choice([500, 750, 1000, 1500, 2000]),
                    'total_seats': 40,
                    'available_seats': 40,
                    'vehicle_type': random.choice(['Bus', 'Train Car', 'Aircraft']),
                    'amenities': 'WiFi, Air Conditioning, Power outlets, Meal service',
                    'is_active': True,
                }
            )
            routes.append(route)
            if created:
                self.stdout.write(f'Created route: {route}')

        # Create schedules for next 30 days
        for route in routes:
            for day in range(30):
                departure_date = timezone.now().date() + timedelta(days=day)
                schedule, created = Schedule.objects.get_or_create(
                    route=route,
                    departure_date=departure_date,
                    defaults={
                        'available_seats': route.total_seats,
                        'status': 'scheduled',
                        'frequency': 'daily',
                    }
                )
                if created:
                    # Create seats for the schedule
                    for seat_num in range(1, route.total_seats + 1):
                        seat, _ = Seat.objects.get_or_create(
                            schedule=schedule,
                            seat_number=str(seat_num),
                            defaults={
                                'status': 'available',
                                'price': route.price_per_seat,
                            }
                        )

        self.stdout.write(self.style.SUCCESS('Successfully created sample data!'))
