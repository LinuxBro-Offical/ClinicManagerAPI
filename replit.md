# Clinic Management System

## Overview
A comprehensive Clinic Management System backend built with Django and Django REST Framework. The system supports multi-role access control (Admin, Doctor, Receptionist, Patient) with JWT authentication and provides REST API endpoints for managing a complete clinic workflow.

## Technology Stack
- **Backend Framework**: Django 5.2.7
- **API Framework**: Django REST Framework 3.16.1
- **Authentication**: JWT (Simple JWT)
- **Database**: PostgreSQL
- **API Documentation**: drf-yasg (Swagger/ReDoc)
- **CORS**: django-cors-headers (for React frontend integration)

## Project Structure
```
clinic_management/
├── accounts/          # User authentication and role-based access
├── patients/          # Patient management
├── doctors/           # Doctor profiles and management
├── appointments/      # Appointment scheduling with conflict validation
├── prescriptions/     # Prescription management
└── billing/          # Billing and payment tracking
```

## Features Implemented

### 1. Authentication System (accounts app)
- Custom User model with role-based access (Admin, Doctor, Receptionist, Patient)
- User fields: username, email, role, phone, gender, address, date_of_birth
- JWT token authentication
- User registration and login endpoints
- Password change functionality
- Profile management

### 2. Patient Management (patients app)
- Complete patient CRUD operations
- Fields: name, age, gender, contact, address, medical_history, allergies, emergency_contact
- Linked to User model with role=Patient
- Role-based access: Admin can manage all, patients can view their own profile

### 3. Doctor Management (doctors app)
- Doctor profile management
- Fields: name, specialization, qualifications, contact_info, availability, consultation_fee
- Linked to User model with role=Doctor
- Filter by specialization
- Search by name or specialization

### 4. Appointment Management (appointments app)
- Book and manage appointments
- Automatic time conflict validation (prevents double-booking)
- Fields: patient, doctor, appointment_date, appointment_time, reason, status
- Status options: Scheduled, Completed, Cancelled
- Role-based access:
  - Patients: create own appointments, view own
  - Doctors: view their appointments
  - Admin/Receptionist: manage all appointments

### 5. Prescription Management (prescriptions app)
- Doctors create prescriptions for patients
- Fields: patient, doctor, appointment, medicine_name, dosage, frequency, duration, notes
- Linked to appointments
- Role-based access: Only doctors can create prescriptions

### 6. Billing System (billing app)
- Manage bills and payments
- Fields: patient, doctor, appointment, amount, discount, tax, total_amount, status
- Automatic total calculation: total = amount - discount + tax
- Payment status: Paid, Pending
- Role-based access: Admin/Receptionist can manage, patients view their own

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - Login (get JWT tokens)
- `POST /api/auth/token/refresh/` - Refresh access token
- `GET /api/auth/users/me/` - Get current user profile
- `POST /api/auth/users/change_password/` - Change password

### Patients
- `GET /api/patients/` - List patients
- `POST /api/patients/` - Create patient (Admin only)
- `GET /api/patients/{id}/` - Get patient details
- `PUT /api/patients/{id}/` - Update patient (Admin only)
- `DELETE /api/patients/{id}/` - Delete patient (Admin only)

### Doctors
- `GET /api/doctors/` - List doctors (supports filtering by specialization)
- `POST /api/doctors/` - Create doctor (Admin only)
- `GET /api/doctors/{id}/` - Get doctor details
- `PUT /api/doctors/{id}/` - Update doctor (Admin only)
- `DELETE /api/doctors/{id}/` - Delete doctor (Admin only)

### Appointments
- `GET /api/appointments/` - List appointments (filtered by role)
- `POST /api/appointments/` - Create appointment
- `GET /api/appointments/{id}/` - Get appointment details
- `PUT /api/appointments/{id}/` - Update appointment
- `DELETE /api/appointments/{id}/` - Delete appointment

### Prescriptions
- `GET /api/prescriptions/` - List prescriptions (filtered by role)
- `POST /api/prescriptions/` - Create prescription (Doctor only)
- `GET /api/prescriptions/{id}/` - Get prescription details
- `PUT /api/prescriptions/{id}/` - Update prescription (Doctor only)
- `DELETE /api/prescriptions/{id}/` - Delete prescription (Doctor only)

### Billing
- `GET /api/billing/` - List bills (filtered by role)
- `POST /api/billing/` - Create bill (Admin/Receptionist only)
- `GET /api/billing/{id}/` - Get bill details
- `PUT /api/billing/{id}/` - Update bill (Admin/Receptionist only)
- `DELETE /api/billing/{id}/` - Delete bill (Admin/Receptionist only)

### API Documentation
- `/swagger/` - Swagger UI documentation
- `/redoc/` - ReDoc documentation

## Sample Data Created

### Users
1. **Admin**: 
   - Username: `admin`
   - Password: `admin123`
   - Email: admin@clinic.com

2. **Doctors**:
   - Dr. John Smith (Cardiology): `dr_smith` / `doctor123`
   - Dr. Sarah Johnson (Pediatrics): `dr_johnson` / `doctor123`

3. **Patients**:
   - Alice Brown: `patient_alice` / `patient123`
   - Bob Wilson: `patient_bob` / `patient123`
   - Carol Davis: `patient_carol` / `patient123`

4. **Receptionist**:
   - Jane: `receptionist` / `recept123`

### Sample Data Includes
- 2 doctors with different specializations
- 3 patients with medical histories
- 3 appointments (1 completed, 2 scheduled)
- 1 prescription for completed appointment
- 3 billing records

## Database Configuration
The system uses PostgreSQL database with the following environment variables:
- `PGDATABASE` - Database name
- `PGUSER` - Database user
- `PGPASSWORD` - Database password
- `PGHOST` - Database host
- `PGPORT` - Database port

## Security Features
- **JWT-based authentication**: 5-hour access tokens, 1-day refresh tokens
- **Role-based access control**: Custom permission classes for endpoint protection
- **Secure user registration**: Public registration creates patient accounts only (no privilege escalation)
- **Role protection**: Only admins can assign privileged roles (doctor, receptionist, admin)
- **Role immutability**: Users cannot modify their own role to escalate privileges
- **Password validation**: Django's built-in password validators
- **CORS configuration**: Configured for React frontend integration
- **Secure password hashing**: Django's PBKDF2 algorithm

## Admin Panel
Django admin panel is available at `/admin/` with full CRUD capabilities for all models.

## Recent Changes
- Initial project setup with Django 5+ and DRF
- Implemented all 6 core apps with models, serializers, views, and URLs
- Created custom User model with role-based access
- Implemented JWT authentication
- Added time conflict validation for appointments
- Automatic total calculation in billing
- Set up PostgreSQL database
- Created sample data for testing
- Configured CORS for React frontend integration
- Added API documentation with Swagger/ReDoc

## How to Run
The Django development server is configured to run on port 5000. Access the API at:
- API endpoints: http://0.0.0.0:5000/api/
- Admin panel: http://0.0.0.0:5000/admin/
- API docs: http://0.0.0.0:5000/swagger/
