# Online Ticketing Platform for Transport

A comprehensive Django-based web application for booking transport tickets online. This platform allows users to search, book, and manage tickets for various transport services including buses, trains, flights, and coaches.

## 🎯 Features

### For Users
- **Search & Browse**: Search transport routes by departure/arrival cities and date
- **Seat Selection**: Interactive seat selection with real-time pricing
- **Easy Booking**: Multi-step booking process (Search → Seats → Passenger Details → Payment)
- **User Accounts**: Register, login, and manage profile information
- **Booking Management**: View all bookings and cancel if needed
- **Reviews & Ratings**: Read and write reviews for transport companies
- **Promo Codes**: Apply discount codes during checkout
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile

### For Companies
- **Company Profiles**: Manage company information and ratings
- **Route Management**: Create and manage transport routes
- **Schedule Management**: Set departure dates and availability
- **Booking Management**: View all bookings and payments
- **Admin Dashboard**: Beautiful admin interface for management

### Technical Features
- **REST API**: Full-featured API for mobile and third-party integrations
- **Payment Processing**: Ready for Stripe integration
- **Email Notifications**: System ready for email confirmations
- **User Authentication**: Secure login and registration with JWT support
- **Database**: SQLite for development, PostgreSQL ready for production
- **Admin Panel**: Django admin with optimized interfaces

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
   ```bash
   cd ticketing_platform
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root:
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

   Visit `http://localhost:8000` in your browser.

## 📁 Project Structure

```
ticketing_platform/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── ticketing_platform/          # Main project folder
│   ├── settings.py             # Project settings
│   ├── urls.py                 # URL routing
│   └── wsgi.py                 # WSGI configuration
├── ticketing_app/              # Main application
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── urls.py                 # App URL routing
│   ├── admin.py                # Admin configuration
│   ├── tests.py                # Unit tests
│   ├── api/                    # REST API
│   │   ├── serializers.py      # DRF serializers
│   │   ├── views.py            # API viewsets
│   │   └── urls.py             # API routing
│   ├── templates/              # HTML templates
│   │   ├── base.html           # Base template
│   │   ├── home.html           # Home page
│   │   ├── search_results.html # Search results
│   │   └── ... (other templates)
│   └── static/                 # Static files (CSS, JS)
```

## 📚 Database Models

### Core Models
1. **TransportCompany** - Transport service providers
2. **Route** - Travel routes between cities
3. **Schedule** - Departure dates and availability
4. **Seat** - Individual seats in vehicles
5. **Booking** - Ticket reservations
6. **Payment** - Payment transaction records
7. **Review** - User reviews and ratings
8. **UserProfile** - Extended user information
9. **PromotionalOffer** - Discount codes and offers

## 🔌 REST API Endpoints

### Companies
- `GET /api/companies/` - List all companies
- `GET /api/companies/{id}/routes/` - Get routes by company
- `GET /api/companies/{id}/reviews/` - Get reviews by company

### Routes
- `GET /api/routes/` - List all routes
- `GET /api/routes/{id}/schedules/` - Get schedules for a route

### Bookings (Authenticated)
- `GET /api/bookings/` - List user's bookings
- `POST /api/bookings/` - Create a new booking
- `POST /api/bookings/{id}/cancel/` - Cancel a booking

### Reviews (Authenticated)
- `GET /api/reviews/` - List reviews
- `POST /api/reviews/` - Create a review

### Offers
- `GET /api/offers/` - List active offers
- `GET /api/offers/validate_code/` - Validate promo code

## 🎨 UI Features

- **Modern Design**: Clean, professional interface with Bootstrap 5
- **Interactive Elements**: 
  - Animated seat selection grid
  - Real-time price calculation
  - Smooth transitions and hover effects
- **Responsive Layout**: Mobile-first approach
- **Beautiful Color Scheme**: Professional blue theme with accent colors
- **Icons**: Font Awesome icons throughout

## 🔒 Security Features

- CSRF protection on all forms
- Password validation
- Email validation
- Session management
- SQL injection prevention (ORM)
- CORS configuration
- Admin authentication required

## 📧 Email Configuration

Configure email settings in `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

## 💳 Payment Integration

The platform is ready for Stripe integration:
1. Add Stripe keys to `.env`
2. Implement payment processing in views
3. Update templates with Stripe.js

## 🧪 Testing

Run tests with:
```bash
python manage.py test
```

## 🔄 Data Migration

To migrate from SQLite to PostgreSQL:

1. Install PostgreSQL adapter:
   ```bash
   pip install psycopg2-binary
   ```

2. Update `DATABASES` in `settings.py`:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'ticketing_db',
           'USER': 'postgres',
           'PASSWORD': 'password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

## 📦 Deployment

### Running with Gunicorn

```bash
pip install gunicorn
gunicorn ticketing_platform.wsgi:application --bind 0.0.0.0:8000
```

### Running with Docker

```bash
docker build -t ticketing-platform .
docker run -p 8000:8000 ticketing-platform
```

## 👥 User Roles

1. **Customers** - Browse and book tickets
2. **Admins** - Manage companies, routes, and bookings
3. **API Users** - Access via REST API

## 📞 Support

For issues or questions:
1. Check the FAQ section
2. Contact support via email
3. Check GitHub issues

## 📄 License

This project is licensed under the MIT License.

## 🙏 Contributing

Contributions are welcome! Please feel free to fork and submit pull requests.

## 📈 Performance Optimization

- Database indexing on frequently queried fields
- Pagination for list views (10 items per page)
- Static file caching
- Query optimization with select_related() and prefetch_related()

## 🔮 Future Enhancements

- Real-time seat availability updates
- Wallet/loyalty points system
- Multi-language support
- Advanced analytics dashboard
- Integration with multiple payment gateways
- Mobile app (React Native)
- Video tutorials
- Better error handling and logging

---

**Happy Booking!** 🎫
