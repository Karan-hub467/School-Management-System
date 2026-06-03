# School Management System

A comprehensive, production-ready School Management System built with Django and PostgreSQL.

## Features

### User Roles & Authentication
- Admin, Teacher, Student, Parent roles with RBAC
- Secure authentication with role-based dashboards
- Profile management and password change

### Student Management
- CRUD operations for student records
- Assign students to classes and sections
- Document uploads and academic history tracking

### Teacher Management
- Teacher profiles with qualifications and experience
- Subject and class assignments
- Employment type tracking

### Academics
- Class/Grade and Section management
- Subject creation and assignment
- **Examination System**: Create exams, record marks, auto-grade calculation
- **Timetable**: Create and manage class schedules

### Attendance System
- Daily attendance tracking with multiple statuses
- Per-subject and per-class attendance
- Attendance reports and statistics

### Finance & Fees
- Fee structure management per class/term
- Payment recording with multiple payment methods
- Expense tracking
- Automatic receipt number generation

### Communication
- Announcements with priority levels and audience targeting
- Internal messaging system (inbox/compose)
- Notifications system

### Reports
- Attendance reports with monthly summaries
- Academic performance reports with GPA calculation
- Fee collection reports
- Student report cards (printable)

### REST API
- Full REST API via Django REST Framework
- Filtering, searching, and pagination
- Role-based API access

## Tech Stack

- **Backend**: Django 5.1 + Django REST Framework
- **Database**: PostgreSQL
- **Frontend**: Django Templates + Bootstrap 5
- **UI**: Font Awesome Icons, Responsive Design

## Installation

### Prerequisites
- Python 3.10+
- PostgreSQL
- pip / virtualenv

### Setup Steps

1. **Clone the repository**
```bash
git clone <repo-url>
cd school_management
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your database credentials and settings
```

5. **Create PostgreSQL database**
```bash
createdb school_management
```

6. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

7. **Seed sample data**
```bash
python manage.py seed_data
```

8. **Create static files**
```bash
python manage.py collectstatic --noinput
```

9. **Run server**
```bash
python manage.py runserver
```

10. **Access the application**
- Web: http://localhost:8000
- Admin: http://localhost:8000/admin/

## Default Login Credentials

After running `seed_data`:

| Role    | Username  | Password    |
|---------|-----------|-------------|
| Admin   | admin     | admin123    |
| Teacher | teacher1  | teacher123  |
| Teacher | teacher2  | teacher123  |
| Teacher | teacher3  | teacher123  |
| Student | student1  | student123  |
| Student | student2  | student123  |
| Student | student3  | student123  |
| Student | student4  | student123  |
| Student | student5  | student123  |
| Parent  | parent1   | parent123   |
| Parent  | parent2   | parent123   |

## Project Structure

```
school_management/
├── manage.py
├── requirements.txt
├── .env
├── README.md
├── school_management/
│   ├── settings.py       # Django settings with env vars
│   ├── urls.py           # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── users/            # Authentication, User model, Notifications
│   ├── students/         # Student management
│   ├── teachers/         # Teacher management
│   ├── academics/        # Classes, Subjects, Exams, Timetable
│   ├── attendance/       # Attendance tracking
│   ├── finance/          # Fees, Payments, Expenses
│   ├── communication/    # Announcements, Messages
│   └── reports/          # Reports dashboard
├── templates/            # Global templates
│   ├── base.html
│   ├── dashboard/
│   ├── registration/
│   └── includes/
└── static/               # CSS, JS, Images
```

## API Endpoints

The system includes REST API endpoints under `/api/`:

- `GET/POST /api/users/` - User management
- `GET/POST /api/students/` - Student records
- `GET/POST /api/classes/` - Class management
- `GET/POST /api/subjects/` - Subject management
- `GET/POST /api/exams/` - Exam management
- `GET/POST /api/exam-results/` - Exam results
- `GET/POST /api/timetables/` - Timetable entries
- `GET/POST /api/attendance/` - Attendance records
- `GET/POST /api/fee-structures/` - Fee structures
- `GET/POST /api/fee-payments/` - Fee payments

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| SECRET_KEY | Django secret key | (required) |
| DEBUG | Debug mode | True |
| DB_NAME | PostgreSQL database name | school_management |
| DB_USER | Database user | postgres |
| DB_PASSWORD | Database password | postgres |
| DB_HOST | Database host | localhost |
| DB_PORT | Database port | 5432 |
| EMAIL_HOST | SMTP server | smtp.gmail.com |
| EMAIL_PORT | SMTP port | 587 |
| EMAIL_HOST_USER | SMTP user | - |
| EMAIL_HOST_PASSWORD | SMTP password | - |

## License

MIT License
