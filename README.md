# Doctor Availability and Appointment Management System

This project is a Django-based RESTful API for managing doctor availability and patient appointments. It provides functionality for user registration, authentication, managing doctor schedules, and booking appointments.

## Features

- **User Roles**: Admin, Doctor, and Patient.
- **Authentication**: JWT-based authentication with token refresh and logout functionality.
- **Doctor Availability**: Doctors can set their availability schedules.
- **Appointments**: Patients can book appointments based on doctor availability.
- **Role-Based Permissions**: Access control based on user roles.

## Technologies Used

- **Backend**: Django, Django REST Framework
- **Authentication**: JWT (via `rest_framework_simplejwt`)
- **Database**: SQLite (default, can be replaced with other databases)

## Installation

1. Clone the repository:

   ```bash
   git clone doctor_availability_drf.git
   cd doctor_availability_drf
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:

   ```bash
   python manage.py migrate
   ```

5. Create a superuser:

   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Authentication

- `POST /register/`: Register a new user.
- `POST /login/`: Obtain JWT tokens.
- `POST /refresh/`: Refresh JWT tokens.
- `POST /logout/`: Logout and blacklist tokens.

### User Profile

- `GET /profile/`: Retrieve user profile.
- `PUT /profile/`: Update user profile.
- `POST /change-password/`: Change user password.

### Doctor Availability

- `GET /api/availability/`: List availability for all doctors or a specific doctor.
- `POST /api/availability/create/`: Create availability (Doctor only).
- `GET /api/availability/<id>/`: Retrieve, update, or delete availability (Doctor only).

### Appointments

- `POST /api/appointments/create/`: Book an appointment (Patient only).
- `GET /api/appointments/my/`: List patient appointments (Patient only).
- `GET /api/appointments/doctor/`: List doctor appointments (Doctor only).
- `PUT /api/appointments/doctor/<id>/status/`: Update appointment status (Doctor only).
- `GET /api/appointments/admin/`: List all appointments (Admin only).

## Project Structure

- `accounts/`: User authentication and profile management.
- `availability/`: Doctor availability management.
- `appointments/`: Appointment booking and management.
- `doctor_availability/`: Project settings and configurations.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
