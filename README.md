# Clinic Management System API

A comprehensive Django REST Framework backend for managing clinic operations with multi-role access control.

## Features

- **Multi-role Authentication**: Admin, Doctor, Receptionist, Patient
- **JWT Token Authentication**: Secure access with refresh tokens
- **Patient Management**: Complete CRUD with medical history tracking
- **Doctor Profiles**: Specialization-based filtering and search
- **Appointment Scheduling**: Time conflict validation
- **Prescription Management**: Doctor-patient medication tracking
- **Billing System**: Automated calculations with payment tracking
- **API Documentation**: Interactive Swagger/ReDoc interface

## Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL database

### Installation

1. Dependencies are already installed via `uv`
2. Database migrations are applied
3. Sample data is populated

### Running the Server

The Django development server runs automatically on port 8000:
```bash
python manage.py runserver 0.0.0.0:8000
```

Access the API at: `http://localhost:8000/api/`

## API Documentation

- **Swagger UI**: http://localhost:8000/swagger/
- **ReDoc**: http://localhost:8000/redoc/
- **Admin Panel**: http://localhost:8000/admin/

## Security Features

### Role-Based Access Control
- **User Registration**: Public registration creates patient accounts only
- **Role Assignment**: Only admins can create users with privileged roles (doctor, receptionist, admin)
- **Role Protection**: Users cannot modify their own role to escalate privileges
- **Permission Classes**: Custom permission classes enforce role-based access at the endpoint level

### Authentication
- JWT tokens with 5-hour access token lifetime
- Secure password hashing with Django's built-in validators
- Password change functionality with old password verification

## Sample Credentials

### Admin
- **Username**: `admin`
- **Password**: `admin123`
- **Email**: admin@clinic.com
- **Note**: Only admins can create users with doctor, receptionist, or admin roles

### Doctors
1. **Dr. John Smith** (Cardiology)
   - Username: `dr_smith`
   - Password: `doctor123`

2. **Dr. Sarah Johnson** (Pediatrics)
   - Username: `dr_johnson`
   - Password: `doctor123`

### Patients
1. **Alice Brown**
   - Username: `patient_alice`
   - Password: `patient123`

2. **Bob Wilson**
   - Username: `patient_bob`
   - Password: `patient123`

3. **Carol Davis**
   - Username: `patient_carol`
   - Password: `patient123`

### Receptionist
- **Username**: `receptionist`
- **Password**: `recept123`

## API Usage Examples

### 1. Login & Get JWT Token
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

Response:
```json
{
  "refresh": "eyJ...",
  "access": "eyJ..."
}
```

### 2. Get Current User Profile
```bash
curl -X GET http://localhost:8000/api/auth/users/me/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 3. List All Doctors
```bash
curl -X GET http://localhost:8000/api/doctors/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Filter Doctors by Specialization
```bash
curl -X GET "http://localhost:8000/api/doctors/?specialization=Cardiology" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 5. Create an Appointment (Patient)
```bash
curl -X POST http://localhost:8000/api/appointments/ \
  -H "Authorization: Bearer PATIENT_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "doctor": 1,
    "appointment_date": "2025-10-30",
    "appointment_time": "14:00:00",
    "reason": "Regular checkup"
  }'
```

### 6. List Patient's Prescriptions
```bash
curl -X GET http://localhost:8000/api/prescriptions/ \
  -H "Authorization: Bearer PATIENT_ACCESS_TOKEN"
```

### 7. Create Prescription (Doctor Only)
```bash
curl -X POST http://localhost:8000/api/prescriptions/ \
  -H "Authorization: Bearer DOCTOR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "patient": 1,
    "appointment": 1,
    "medicine_name": "Amoxicillin",
    "dosage": "500mg",
    "frequency": "3 times daily",
    "duration": "7 days",
    "notes": "Take with food"
  }'
```

### 8. View Bills (Patient)
```bash
curl -X GET http://localhost:8000/api/billing/ \
  -H "Authorization: Bearer PATIENT_ACCESS_TOKEN"
```

## API Endpoints Overview

### Authentication (`/api/auth/`)
- `POST /register/` - User registration
- `POST /login/` - Login & get JWT tokens
- `POST /token/refresh/` - Refresh access token
- `GET /users/me/` - Get current user profile
- `POST /users/change_password/` - Change password
- `GET /users/` - List users (Admin only)

### Doctors (`/api/doctors/`)
- `GET /` - List all doctors (supports filtering & search)
- `POST /` - Create doctor (Admin only)
- `GET /{id}/` - Get doctor details
- `PUT /{id}/` - Update doctor (Admin only)
- `DELETE /{id}/` - Delete doctor (Admin only)

### Patients (`/api/patients/`)
- `GET /` - List patients (role-based filtering)
- `POST /` - Create patient (Admin only)
- `GET /{id}/` - Get patient details
- `PUT /{id}/` - Update patient (Admin only)
- `DELETE /{id}/` - Delete patient (Admin only)

### Appointments (`/api/appointments/`)
- `GET /` - List appointments (filtered by role)
- `POST /` - Create appointment
- `GET /{id}/` - Get appointment details
- `PUT /{id}/` - Update appointment
- `DELETE /{id}/` - Cancel appointment

### Prescriptions (`/api/prescriptions/`)
- `GET /` - List prescriptions (filtered by role)
- `POST /` - Create prescription (Doctor only)
- `GET /{id}/` - Get prescription details
- `PUT /{id}/` - Update prescription (Doctor only)
- `DELETE /{id}/` - Delete prescription (Doctor only)

### Billing (`/api/billing/`)
- `GET /` - List bills (filtered by role)
- `POST /` - Create bill (Admin/Receptionist only)
- `GET /{id}/` - Get bill details
- `PUT /{id}/` - Update bill (Admin/Receptionist only)
- `DELETE /{id}/` - Delete bill (Admin/Receptionist only)

## Role-Based Access Control

### Admin
- Full access to all endpoints
- Can manage users, doctors, patients, appointments, prescriptions, and billing

### Doctor
- View all appointments assigned to them
- Create and manage prescriptions
- View patient information

### Receptionist
- Manage appointments for all patients
- Create and manage billing records
- View patient and doctor information

### Patient
- View their own profile
- Create appointments
- View their own appointments, prescriptions, and bills

## Database Schema

### User Model (Custom)
- Role-based authentication
- Fields: username, email, role, phone, gender, address, date_of_birth

### Patient Model
- Linked to User (OneToOne)
- Medical history, allergies, emergency contact

### Doctor Model
- Linked to User (OneToOne)
- Specialization, qualifications, availability, consultation fee

### Appointment Model
- Patient-Doctor relationship
- Time conflict validation
- Status tracking (Scheduled, Completed, Cancelled)

### Prescription Model
- Linked to Patient, Doctor, and Appointment
- Medicine details and dosage instructions

### Billing Model
- Linked to Patient, Doctor, and Appointment
- Automatic total calculation (amount - discount + tax)
- Payment status tracking

## Development Commands

### Create Superuser
```bash
python manage.py createsuperuser
```

### Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Populate Sample Data
```bash
python manage.py populate_data
```

### Run Tests
```bash
python manage.py test
```

## CORS Configuration

The API is configured to accept requests from React frontends. Update `CORS_ALLOWED_ORIGINS` in `settings.py` for production.

## Production Deployment

For production, remember to:
1. Set `DEBUG=False` in settings
2. Update `SECRET_KEY` with a secure value
3. Configure proper database credentials
4. Use a production WSGI server (gunicorn, uwsgi)
5. Set up proper CORS origins
6. Configure static file serving

## Technology Stack

- **Django**: 5.2.7
- **Django REST Framework**: 3.16.1
- **Simple JWT**: 5.5.1
- **PostgreSQL**: Database
- **drf-yasg**: 1.21.11 (API Documentation)
- **django-cors-headers**: 4.9.0
- **django-filter**: 25.2

## Project Structure
```
clinic_management/
├── accounts/              # Authentication & User management
│   ├── models.py          # Custom User model
│   ├── serializers.py     # User serializers
│   ├── views.py           # Auth views
│   ├── permissions.py     # Custom permission classes
│   └── urls.py
├── patients/              # Patient management
├── doctors/               # Doctor management
├── appointments/          # Appointment scheduling
├── prescriptions/         # Prescription management
└── billing/               # Billing & payments
```

## Support

For issues or questions, please refer to the API documentation at `/swagger/` or `/redoc/`.
