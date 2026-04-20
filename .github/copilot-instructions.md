# Transport Ticketing Platform - Setup Notes

## 🎯 Project Overview
A complete Django-based online ticketing platform for transport bookings with:
- User authentication and profiles
- Search and booking system
- REST API
- Beautiful Bootstrap UI
- Admin dashboard

## 📋 Project Features
- Multi-transport support (Bus, Train, Flight, Coach)
- Real-time seat selection
- Payment processing integration
- Review and rating system
- Promotional offers/discounts
- Comprehensive admin panel

## 🚀 Quick Start Commands

### First Time Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup database
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data (optional)
python manage.py populate_sample_data

# Start development server
python manage.py runserver
```

### Access Points
- **Main Site**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API**: http://localhost:8000/api/

## 🗂️ Key Files and Directories

**Models** (ticketing_app/models.py):
- TransportCompany, Route, Schedule, Seat
- Booking, Payment, Review, UserProfile
- PromotionalOffer

**Views** (ticketing_app/views.py):
- Home, search, route details
- Booking workflow (seats → details → payment)
- User profile and management

**Templates**:
- base.html - Master template with navbar and footer
- home.html - Landing page
- search_results.html - Search results
- Booking flow: select_seats.html → passenger_details.html → payment.html → booking_confirmation.html

**API** (ticketing_app/api/):
- DRF serializers and viewsets
- REST endpoints for all models

## 🎨 UI/UX Highlights
- Modern Bootstrap 5 design
- Responsive mobile-first layout
- Interactive seat selection grid
- Real-time price calculation
- Professional color scheme (blue/orange)
- 24/7 customer support info
- Smooth animations and transitions

## 🔐 Security
- CSRF protection
- Password validation
- Session management
- SQL injection prevention (Django ORM)
- Admin authentication

## 💾 Database Schema
9 main models with proper relationships:
- Foreign keys for organizing data
- UUID primary keys for security
- Timestamps on all records
- Status tracking (booking, payment, seat)

## 📱 REST API Endpoints
- GET /api/companies/ - List companies
- GET /api/routes/ - List routes
- GET /api/schedules/ - List schedules
- POST /api/bookings/ - Create booking (auth required)
- GET/POST /api/reviews/ - Reviews (auth required)
- GET /api/offers/validate_code/ - Validate promo

## 🛠️ Customization Points
1. **Colors**: Edit CSS variables in base.html
2. **Email**: Configure SMTP in settings.py
3. **Payment**: Integrate Stripe via payment.html
4. **Database**: Switch to PostgreSQL in settings.py

## 📊 Admin Features
- Colorful status badges
- Inline editing
- Advanced filters
- Search functionality
- Readonly fields for IDs/timestamps

## 🔄 Next Steps
1. Configure .env with SECRET_KEY
2. Set up email service
3. Add Stripe payment keys
4. Deploy to production server
5. Set up SSL/HTTPS
6. Configure CDN for media files

## 📞 Support
For more details, check README.md
