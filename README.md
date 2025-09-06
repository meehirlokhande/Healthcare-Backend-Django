# Healthcare Backend API

A comprehensive REST API built with Django for managing healthcare records. This system allows healthcare administrators to manage patient records, doctor information, and patient-doctor assignments with secure authentication.

## Overview

This project was developed to streamline healthcare record management through a clean, secure API. It handles user registration, patient records, doctor profiles, and the relationships between them. All data is protected through JWT authentication, ensuring that users can only access their own patient records.

## Key Features

- **User Registration & Authentication** - Secure signup and login with JWT tokens
- **Patient Records Management** - Create, view, update, and delete patient information
- **Doctor Database** - Maintain comprehensive doctor profiles and specializations
- **Patient-Doctor Assignments** - Link patients with their assigned doctors
- **User Privacy** - Each user can only access and manage their own patient data
- **Production Ready** - Built with PostgreSQL for reliable data storage

## Technology Stack

- **Backend Framework**: Django 4.2 with Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT tokens via djangorestframework-simplejwt
- **API Documentation**: RESTful endpoints with proper HTTP methods
- **Security**: Password validation, token-based auth, CORS handling

## Prerequisites

Before getting started, make sure you have these installed:

- Python 3.8 or higher
- PostgreSQL 12 or higher
- Git

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd healthcare_backend
```

### 2. Set Up Virtual Environment

```bash
# Create a virtual environment
python -m venv healthcare_env

# Activate it
# On Windows:
healthcare_env\Scripts\activate
# On macOS/Linux:
source healthcare_env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

First, make sure PostgreSQL is running on your system. Then create a new database:

```sql
-- Connect to PostgreSQL as superuser
CREATE DATABASE healthcare_db;
CREATE USER healthcare_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO healthcare_user;
```

### 5. Environment Configuration

Create your environment file from the template:

```bash
# Copy the example file
cp env.example .env

# Edit the .env file with your actual values:
# SECRET_KEY=your-secret-key-here
# DB_NAME=healthcare_db
# DB_USER=healthcare_user
# DB_PASSWORD=your_password
# DB_HOST=localhost
# DB_PORT=5432
# DEBUG=True
```

### 6. Run Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Admin User (Recommended)

```bash
python manage.py createsuperuser
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

Your API will be running at `http://localhost:8000/`

You can access the admin panel at `http://localhost:8000/admin/`

## API Reference

The API follows RESTful conventions and returns JSON responses. All endpoints except registration and login require authentication.

### Authentication Endpoints

**Register a New User**

```http
POST /api/auth/register/
Content-Type: application/json

{
  "name": "Rajiv kumar",
  "email": "rajiv@gmail.com",
  "password": "Rajiv@123!",
  "password_confirm": "Rajiv@123!"
}
```

**User Login**

```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "Ram@example.com",
  "password": "Ram123!"
}
```

**Get User Profile** (requires authentication)

```http
GET /api/auth/profile/
Authorization: Bearer <your_access_token>
```

### Patient Management

**List Your Patients**

```http
GET /api/patients/
Authorization: Bearer <your_access_token>
```

**Create New Patient**

```http
POST /api/patients/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
  "name": "Rohan Jain",
  "email": "Rohan.jain@email.com",
  "phone": "+917896321458",
  "address": "123 Main St, City, State",
  "date_of_birth": "1990-01-15",
  "medical_history": "No known allergies. Regular checkups."
}
```

**Get Patient Details**

```http
GET /api/patients/{id}/
Authorization: Bearer <your_access_token>
```

**Update Patient Information**

```http
PATCH /api/patients/{id}/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
  "medical_history": "Updated medical history..."
}
```

**Delete Patient**

```http
DELETE /api/patients/{id}/
Authorization: Bearer <your_access_token>
```

### Doctor Management

**List All Doctors**

```http
GET /api/doctors/
Authorization: Bearer <your_access_token>
```

**Add New Doctor**

```http
POST /api/doctors/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
  "name": "Dr. Saroj Pal",
  "email": "dr.saroj@hospital.com",
  "phone": "+917896321456",
  "address": "456 Medical Center Dr",
  "specialization": "Cardiology",
  "experience_years": 15,
  "qualifications": "MD, FACC"
}
```

**Get Doctor Details**

```http
GET /api/doctors/{id}/
Authorization: Bearer <your_access_token>
```

**Update Doctor Information**

```http
PATCH /api/doctors/{id}/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
  "experience_years": 16
}
```

**Remove Doctor**

```http
DELETE /api/doctors/{id}/
Authorization: Bearer <your_access_token>
```

### Patient-Doctor Assignments

**List All Active Assignments**

```http
GET /api/mappings/
Authorization: Bearer <your_access_token>
```

**Assign Doctor to Patient**

```http
POST /api/mappings/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
  "patient": 1,
  "doctor": 2,
  "notes": "Initial consultation scheduled"
}
```

**Get Patient's Assigned Doctors**

```http
GET /api/mappings/{patient_id}/
Authorization: Bearer <your_access_token>
```

**Remove Doctor Assignment**

```http
DELETE /api/mappings/{id}/
Authorization: Bearer <your_access_token>
```

## Authentication

This API uses JWT (JSON Web Tokens) for authentication. After registering or logging in, you'll receive an access token that must be included in the Authorization header for protected endpoints:

```http
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...
```

**Important Notes:**

- Tokens expire after 60 minutes
- Users can only access their own patient records
- Doctor records are shared among all authenticated users
- Invalid or expired tokens will return a 401 Unauthorized response

## Data Models

This section describes the main data structures used in the system.

### User Model

- **name** - Full name of the user
- **email** - Email address (used as username)
- **password** - Hashed password
- **date_joined** - Account creation timestamp
- **is_active** - Account status

### Patient Model

- **name** - Patient's full name
- **email** - Contact email
- **phone** - Phone number
- **address** - Home address
- **date_of_birth** - Date of birth
- **medical_history** - Medical notes and history
- **created_by** - Reference to the user who created this patient
- **created_at** - Record creation timestamp

### Doctor Model

- **name** - Doctor's full name
- **email** - Professional email
- **phone** - Contact number
- **address** - Clinic/hospital address
- **specialization** - Medical specialization (e.g., Cardiology)
- **experience_years** - Years of medical experience
- **qualifications** - Educational background and certifications

### Patient-Doctor Mapping Model

- **patient** - Reference to patient
- **doctor** - Reference to doctor
- **notes** - Assignment notes
- **is_active** - Whether the assignment is currently active
- **assigned_at** - Assignment creation timestamp

## Error Handling

The API returns standard HTTP status codes and JSON error messages:

**400 Bad Request** - Invalid request data

```json
{
  "email": ["This field is required."],
  "password": ["Password too short."]
}
```

**401 Unauthorized** - Missing or invalid authentication

```json
{
  "detail": "Authentication credentials were not provided."
}
```

**403 Forbidden** - Access denied

```json
{
  "error": "You can only access your own patients"
}
```

**404 Not Found** - Resource doesn't exist

```json
{
  "detail": "Not found."
}
```

## Development

### Project Structure

```
healthcare_backend/
├── accounts/              # User authentication & JWT handling
│   ├── models.py         # Custom User model
│   ├── serializers.py    # User registration/login serializers
│   ├── views.py          # Auth endpoints
│   └── urls.py           # Auth URL routing
├── patients/             # Patient record management
│   ├── models.py         # Patient model
│   ├── serializers.py    # Patient data serializers
│   ├── views.py          # Patient CRUD endpoints
│   └── urls.py           # Patient URL routing
├── doctors/              # Doctor profile management
│   ├── models.py         # Doctor model
│   ├── serializers.py    # Doctor data serializers
│   ├── views.py          # Doctor CRUD endpoints
│   └── urls.py           # Doctor URL routing
├── mappings/             # Patient-doctor relationships
│   ├── models.py         # Mapping model
│   ├── serializers.py    # Mapping serializers
│   ├── views.py          # Assignment endpoints
│   └── urls.py           # Mapping URL routing
├── healthcare_backend/    # Django project settings
│   ├── settings.py       # Main configuration
│   ├── urls.py          # Root URL configuration
│   └── wsgi.py          # WSGI application
├── requirements.txt      # Python dependencies
├── env.example          # Environment variables template
└── manage.py            # Django management script
```

### Running Tests

```bash
# Run all tests
python manage.py test

# Run tests for specific app
python manage.py test accounts
python manage.py test patients
```

### Code Quality

This project follows Django best practices:

- Model validation and custom managers
- DRF serializers for data validation
- Permission classes for access control
- Proper HTTP status codes
- Clean separation of concerns

## Troubleshooting

### Common Issues

**Database Connection Error**

```
django.db.utils.OperationalError: connection to server at "localhost"
```

- Ensure PostgreSQL is running
- Check database credentials in `.env`
- Verify database exists

**JWT Token Issues**

```
{"detail": "Given token not valid for any token type"}
```

- Token may have expired (60 minutes)
- Re-login to get a fresh token

**Migration Problems**

```bash
# Reset migrations if needed
python manage.py migrate --fake-initial
```

**Permission Denied on Patient Access**

- Users can only access patients they created
- Ensure you're using the correct user token

### Development Server

For development, the built-in Django server is sufficient:

```bash
python manage.py runserver 0.0.0.0:8000
```

For production, use a proper WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn healthcare_backend.wsgi:application
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Make your changes
4. Run tests (`python manage.py test`)
5. Commit your changes (`git commit -am 'Add new feature'`)
6. Push to the branch (`git push origin feature/new-feature`)
7. Create a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

If you have questions about this project, feel free to reach out or create an issue in the repository.
