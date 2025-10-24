from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from clinic_management.patients.models import Patient
from clinic_management.doctors.models import Doctor
from clinic_management.appointments.models import Appointment
from clinic_management.prescriptions.models import Prescription
from clinic_management.billing.models import Billing
from datetime import date, time, timedelta
from decimal import Decimal

User = get_user_model()

class Command(BaseCommand):
    help = 'Populate database with sample data for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample data...')
        
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@clinic.com',
                password='admin123',
                role='admin',
                phone='1234567890',
                gender='male',
                first_name='Admin',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('Admin user created'))
        
        # Create doctor users and profiles
        doctor_data = [
            {
                'username': 'dr_smith',
                'email': 'smith@clinic.com',
                'password': 'doctor123',
                'first_name': 'John',
                'last_name': 'Smith',
                'name': 'Dr. John Smith',
                'specialization': 'Cardiology',
                'qualifications': 'MD, FACC',
                'contact_info': '1234567891',
                'availability': 'Mon-Fri 9AM-5PM',
                'consultation_fee': Decimal('150.00')
            },
            {
                'username': 'dr_johnson',
                'email': 'johnson@clinic.com',
                'password': 'doctor123',
                'first_name': 'Sarah',
                'last_name': 'Johnson',
                'name': 'Dr. Sarah Johnson',
                'specialization': 'Pediatrics',
                'qualifications': 'MD, FAAP',
                'contact_info': '1234567892',
                'availability': 'Mon-Fri 10AM-6PM',
                'consultation_fee': Decimal('120.00')
            }
        ]
        
        doctors = []
        for doc_data in doctor_data:
            if not User.objects.filter(username=doc_data['username']).exists():
                user = User.objects.create_user(
                    username=doc_data['username'],
                    email=doc_data['email'],
                    password=doc_data['password'],
                    role='doctor',
                    phone=doc_data['contact_info'],
                    gender='male' if doc_data['username'] == 'dr_smith' else 'female',
                    first_name=doc_data['first_name'],
                    last_name=doc_data['last_name']
                )
                
                doctor = Doctor.objects.create(
                    user=user,
                    name=doc_data['name'],
                    specialization=doc_data['specialization'],
                    qualifications=doc_data['qualifications'],
                    contact_info=doc_data['contact_info'],
                    availability=doc_data['availability'],
                    consultation_fee=doc_data['consultation_fee']
                )
                doctors.append(doctor)
                self.stdout.write(self.style.SUCCESS(f'Doctor {doc_data["name"]} created'))
        
        # Create patient users and profiles
        patient_data = [
            {
                'username': 'patient_alice',
                'email': 'alice@example.com',
                'password': 'patient123',
                'first_name': 'Alice',
                'last_name': 'Brown',
                'name': 'Alice Brown',
                'age': 32,
                'gender': 'female',
                'contact_no': '1234567893',
                'address': '123 Main St, City',
                'medical_history': 'No major illnesses',
                'allergies': 'Penicillin',
                'emergency_contact': '1234567800'
            },
            {
                'username': 'patient_bob',
                'email': 'bob@example.com',
                'password': 'patient123',
                'first_name': 'Bob',
                'last_name': 'Wilson',
                'name': 'Bob Wilson',
                'age': 45,
                'gender': 'male',
                'contact_no': '1234567894',
                'address': '456 Oak Ave, City',
                'medical_history': 'Hypertension',
                'allergies': 'None',
                'emergency_contact': '1234567801'
            },
            {
                'username': 'patient_carol',
                'email': 'carol@example.com',
                'password': 'patient123',
                'first_name': 'Carol',
                'last_name': 'Davis',
                'name': 'Carol Davis',
                'age': 28,
                'gender': 'female',
                'contact_no': '1234567895',
                'address': '789 Pine Rd, City',
                'medical_history': 'Asthma',
                'allergies': 'Dust',
                'emergency_contact': '1234567802'
            }
        ]
        
        patients = []
        for pat_data in patient_data:
            if not User.objects.filter(username=pat_data['username']).exists():
                user = User.objects.create_user(
                    username=pat_data['username'],
                    email=pat_data['email'],
                    password=pat_data['password'],
                    role='patient',
                    phone=pat_data['contact_no'],
                    gender=pat_data['gender'],
                    first_name=pat_data['first_name'],
                    last_name=pat_data['last_name']
                )
                
                patient = Patient.objects.create(
                    user=user,
                    name=pat_data['name'],
                    age=pat_data['age'],
                    gender=pat_data['gender'],
                    contact_no=pat_data['contact_no'],
                    address=pat_data['address'],
                    medical_history=pat_data['medical_history'],
                    allergies=pat_data['allergies'],
                    emergency_contact=pat_data['emergency_contact']
                )
                patients.append(patient)
                self.stdout.write(self.style.SUCCESS(f'Patient {pat_data["name"]} created'))
        
        # Create receptionist user
        if not User.objects.filter(username='receptionist').exists():
            User.objects.create_user(
                username='receptionist',
                email='receptionist@clinic.com',
                password='recept123',
                role='receptionist',
                phone='1234567896',
                gender='female',
                first_name='Jane',
                last_name='Receptionist'
            )
            self.stdout.write(self.style.SUCCESS('Receptionist user created'))
        
        # Get doctors and patients for creating appointments
        doctors = list(Doctor.objects.all()[:2])
        patients = list(Patient.objects.all()[:3])
        
        if doctors and patients:
            # Create some appointments
            today = date.today()
            appointments = [
                {
                    'patient': patients[0],
                    'doctor': doctors[0],
                    'appointment_date': today + timedelta(days=1),
                    'appointment_time': time(10, 0),
                    'reason': 'Regular checkup',
                    'status': 'scheduled'
                },
                {
                    'patient': patients[1],
                    'doctor': doctors[1],
                    'appointment_date': today + timedelta(days=2),
                    'appointment_time': time(11, 0),
                    'reason': 'Follow-up consultation',
                    'status': 'scheduled'
                },
                {
                    'patient': patients[2],
                    'doctor': doctors[0],
                    'appointment_date': today - timedelta(days=1),
                    'appointment_time': time(14, 0),
                    'reason': 'Chest pain',
                    'status': 'completed'
                }
            ]
            
            created_appointments = []
            for apt_data in appointments:
                if not Appointment.objects.filter(
                    patient=apt_data['patient'],
                    doctor=apt_data['doctor'],
                    appointment_date=apt_data['appointment_date'],
                    appointment_time=apt_data['appointment_time']
                ).exists():
                    appointment = Appointment.objects.create(**apt_data)
                    created_appointments.append(appointment)
                    self.stdout.write(self.style.SUCCESS(f'Appointment created for {appointment.patient.name}'))
            
            # Create prescriptions for completed appointments
            if created_appointments:
                completed_apt = [apt for apt in created_appointments if apt.status == 'completed']
                for apt in completed_apt:
                    if not Prescription.objects.filter(appointment=apt).exists():
                        prescription = Prescription.objects.create(
                            patient=apt.patient,
                            doctor=apt.doctor,
                            appointment=apt,
                            medicine_name='Aspirin',
                            dosage='100mg',
                            frequency='Once daily',
                            duration='30 days',
                            notes='Take with food'
                        )
                        self.stdout.write(self.style.SUCCESS(f'Prescription created for {prescription.patient.name}'))
                
                # Create billing records
                for apt in created_appointments:
                    if not Billing.objects.filter(appointment=apt).exists():
                        billing = Billing.objects.create(
                            patient=apt.patient,
                            doctor=apt.doctor,
                            appointment=apt,
                            amount=apt.doctor.consultation_fee,
                            discount=Decimal('10.00'),
                            tax=Decimal('15.00'),
                            status='paid' if apt.status == 'completed' else 'pending'
                        )
                        self.stdout.write(self.style.SUCCESS(f'Billing record created for {billing.patient.name}'))
        
        self.stdout.write(self.style.SUCCESS('Sample data population completed!'))
