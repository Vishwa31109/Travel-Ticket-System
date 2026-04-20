"""
Views for the ticketing_app.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView
from django.db.models import Q, Avg
from django.http import JsonResponse, HttpResponse
from .models import (
    TransportCompany, Route, Schedule, Booking, Seat, 
    Payment, Review, PromotionalOffer, UserProfile
)
from django.utils import timezone
from datetime import datetime, timedelta


def home(request):
    """Home page view."""
    featured_companies = TransportCompany.objects.filter(is_verified=True).order_by('-rating')[:6]
    recent_bookings_count = Booking.objects.filter(user=request.user).count() if request.user.is_authenticated else 0
    context = {
        'featured_companies': featured_companies,
        'recent_bookings_count': recent_bookings_count,
    }
    return render(request, 'ticketing_app/home.html', context)


def search_routes(request):
    """Search routes based on filters."""
    departure_city = request.GET.get('departure_city', '')
    arrival_city = request.GET.get('arrival_city', '')
    departure_date = request.GET.get('departure_date', '')
    
    routes = Route.objects.filter(is_active=True, available_seats__gt=0)
    
    if departure_city:
        routes = routes.filter(departure_city__icontains=departure_city)
    
    if arrival_city:
        routes = routes.filter(arrival_city__icontains=arrival_city)
    
    if departure_date:
        routes = routes.filter(schedules__departure_date=departure_date)
    
    # Split amenities for each route
    for route in routes:
        route.amenities_list = [a.strip() for a in route.amenities.split(',')]
    
    context = {
        'routes': routes,
        'departure_city': departure_city,
        'arrival_city': arrival_city,
        'departure_date': departure_date,
    }
    return render(request, 'ticketing_app/search_results.html', context)


def route_detail(request, route_id):
    """Display detailed view of a route."""
    route = get_object_or_404(Route, id=route_id)
    schedules = route.schedules.filter(status__in=['scheduled', 'ongoing'])
    reviews = Review.objects.filter(company=route.company).order_by('-created_at')[:5]
    avg_rating = Review.objects.filter(company=route.company).aggregate(Avg('rating'))['rating__avg'] or 0
    
    # Split amenities for display
    route.amenities_list = [a.strip() for a in route.amenities.split(',')]
    
    context = {
        'route': route,
        'schedules': schedules,
        'reviews': reviews,
        'avg_rating': avg_rating,
    }
    return render(request, 'ticketing_app/route_detail.html', context)


@login_required(login_url='login')
def select_seats(request, schedule_id):
    """Select seats for booking."""
    schedule = get_object_or_404(Schedule, id=schedule_id)
    seats = schedule.seats.all()
    
    if request.method == 'POST':
        selected_seat_ids = request.POST.getlist('selected_seats')
        request.session['selected_seats'] = selected_seat_ids
        request.session['schedule_id'] = str(schedule_id)
        return redirect('passenger_details', schedule_id=schedule_id)
    
    context = {
        'schedule': schedule,
        'seats': seats,
    }
    return render(request, 'ticketing_app/select_seats.html', context)


@login_required(login_url='login')
def passenger_details(request, schedule_id):
    """Collect passenger details."""
    schedule = get_object_or_404(Schedule, id=schedule_id)
    
    if request.method == 'POST':
        passenger_name = request.POST.get('passenger_name')
        passenger_email = request.POST.get('passenger_email')
        passenger_phone = request.POST.get('passenger_phone')
        special_requests = request.POST.get('special_requests', '')
        
        request.session['passenger_name'] = passenger_name
        request.session['passenger_email'] = passenger_email
        request.session['passenger_phone'] = passenger_phone
        request.session['special_requests'] = special_requests
        
        return redirect('payment', schedule_id=schedule_id)
    
    context = {
        'schedule': schedule,
    }
    return render(request, 'ticketing_app/passenger_details.html', context)


@login_required(login_url='login')
def payment(request, schedule_id):
    """Payment page."""
    schedule = get_object_or_404(Schedule, id=schedule_id)
    selected_seats = Seat.objects.filter(id__in=request.session.get('selected_seats', []))
    total_price = sum(seat.price for seat in selected_seats)
    
    # Apply promotional offer if available
    promo_code = request.GET.get('promo_code', '')
    discount = 0
    if promo_code:
        try:
            offer = PromotionalOffer.objects.get(
                code=promo_code,
                is_active=True,
                valid_from__lte=timezone.now(),
                valid_until__gte=timezone.now()
            )
            if offer.offer_type == 'percentage':
                discount = (total_price * offer.discount_value) / 100
            else:
                discount = offer.discount_value
            total_price -= discount
        except PromotionalOffer.DoesNotExist:
            messages.warning(request, 'Invalid promotional code.')
    
    context = {
        'schedule': schedule,
        'selected_seats': selected_seats,
        'total_price': total_price,
        'discount': discount,
        'promo_code': promo_code,
    }
    return render(request, 'ticketing_app/payment.html', context)


@login_required(login_url='login')
def confirm_booking(request, schedule_id):
    """Confirm and create booking."""
    if request.method == 'POST':
        schedule = get_object_or_404(Schedule, id=schedule_id)
        selected_seat_ids = request.session.get('selected_seats', [])
        
        # Create booking
        booking = Booking.objects.create(
            user=request.user,
            schedule=schedule,
            passenger_name=request.session.get('passenger_name'),
            passenger_email=request.session.get('passenger_email'),
            passenger_phone=request.session.get('passenger_phone'),
            special_requests=request.session.get('special_requests', ''),
            total_price=request.POST.get('total_price'),
            status='confirmed',
            payment_status='paid',
        )
        
        # Assign seats
        seats = Seat.objects.filter(id__in=selected_seat_ids)
        booking.seats.set(seats)
        
        # Update seat status
        for seat in seats:
            seat.status = 'booked'
            seat.save()
        
        # Create payment record
        Payment.objects.create(
            booking=booking,
            amount=booking.total_price,
            payment_method=request.POST.get('payment_method', 'credit_card'),
            transaction_id=f"TXN-{booking.id}",
            status='successful',
        )
        
        # Clear session
        for key in ['selected_seats', 'schedule_id', 'passenger_name', 'passenger_email', 'passenger_phone', 'special_requests']:
            if key in request.session:
                del request.session[key]
        
        messages.success(request, f'Booking confirmed! Reference: {booking.booking_reference}')
        return redirect('booking_confirmation', booking_id=booking.id)
    
    return redirect('home')


@login_required(login_url='login')
def booking_confirmation(request, booking_id):
    """Display booking confirmation."""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    context = {
        'booking': booking,
    }
    return render(request, 'ticketing_app/booking_confirmation.html', context)


@login_required(login_url='login')
def my_bookings(request):
    """Display user's bookings."""
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    context = {
        'bookings': bookings,
    }
    return render(request, 'ticketing_app/my_bookings.html', context)


@login_required(login_url='login')
def cancel_booking(request, booking_id):
    """Cancel a booking."""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.cancellation_date = timezone.now()
        booking.save()
        
        # Release seats
        for seat in booking.seats.all():
            seat.status = 'available'
            seat.save()
        
        messages.success(request, 'Booking cancelled successfully.')
        return redirect('my_bookings')
    
    context = {
        'booking': booking,
    }
    return render(request, 'ticketing_app/cancel_booking.html', context)


@login_required(login_url='login')
def add_review(request, company_id):
    """Add a review for a transport company."""
    company = get_object_or_404(TransportCompany, id=company_id)
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        title = request.POST.get('title')
        comment = request.POST.get('comment')
        
        Review.objects.create(
            user=request.user,
            company=company,
            rating=rating,
            title=title,
            comment=comment,
        )
        messages.success(request, 'Review added successfully!')
        return redirect('company_detail', company_id=company_id)
    
    context = {
        'company': company,
    }
    return render(request, 'ticketing_app/add_review.html', context)


def company_list(request):
    """Display list of transport companies."""
    companies = TransportCompany.objects.filter(is_verified=True).annotate(
        avg_rating=Avg('reviews__rating')
    ).order_by('-avg_rating')
    
    context = {
        'companies': companies,
    }
    return render(request, 'ticketing_app/company_list.html', context)


def company_detail(request, company_id):
    """Display detailed view of a company."""
    company = get_object_or_404(TransportCompany, id=company_id)
    routes = company.routes.filter(is_active=True)
    reviews = Review.objects.filter(company=company).order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    
    context = {
        'company': company,
        'routes': routes,
        'reviews': reviews,
        'avg_rating': avg_rating,
    }
    return render(request, 'ticketing_app/company_detail.html', context)


def register(request):
    """User registration."""
    from django.contrib.auth.models import User
    
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('register')
        
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        
        UserProfile.objects.create(user=user)
        messages.success(request, 'Registration successful! Please login.')
        return redirect('login')
    
    return render(request, 'ticketing_app/register.html')


def user_login(request):
    """User login."""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid email or password.')
    
    return render(request, 'ticketing_app/login.html')


@login_required(login_url='login')
def user_logout(request):
    """User logout."""
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('home')


@login_required(login_url='login')
def user_profile(request):
    """User profile page."""
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        profile.phone = request.POST.get('phone')
        profile.date_of_birth = request.POST.get('date_of_birth')
        profile.address = request.POST.get('address')
        profile.city = request.POST.get('city')
        profile.state = request.POST.get('state')
        profile.postal_code = request.POST.get('postal_code')
        profile.country = request.POST.get('country')
        profile.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('user_profile')
    
    context = {
        'profile': profile,
    }
    return render(request, 'ticketing_app/user_profile.html', context)
