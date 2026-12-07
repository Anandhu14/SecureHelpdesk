# Secure Helpdesk Ticket Management System

## Project Overview

The Secure Helpdesk Ticket Management System is a web-based application developed using Python and Django.

It allows customers to submit support tickets and enables support staff to manage, assign, update and track those tickets.

The system includes user authentication, ticket management and staff access controls.

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- Git and GitHub

## Implemented Features

### User Authentication
- User registration
- User login and logout
- Django authentication system
- Staff and customer accounts

### Customer Features
- Create support tickets
- View personal support tickets
- Check ticket priority and status

### Staff Features
- Access the staff dashboard
- View all support tickets
- Assign tickets to users
- Update ticket status
- Delete support tickets with confirmation
- Staff can assign tickets only to authorised staff members.

### Ticket Management (CRUD)

| Operation | Implementation |
|---|---|
| Create | Customers can create support tickets |
| Read | Customers view their own tickets; staff view all tickets |
| Update | Staff can change ticket assignments and statuses |
| Delete | Staff can delete tickets |

### Ticket Information

Each support ticket contains:

- Ticket ID
- Title
- Description
- Created By
- Assigned To
- Priority (Low, Medium, High)
- Status (Open, In Progress, Resolved, Closed)
- Created Date
- Updated Date

## Security Features

- Django authentication and password hashing
- Login protection for authenticated pages
- Staff-only access to the staff dashboard
- Server-side form validation
- CSRF tokens in ticket update and delete forms
- SQL injection protection through Django ORM
- XSS protection through Django template auto-escaping
- Environment variables for storing the Django secret key
- Sensitive local files excluded from Git using `.gitignore`

## Security Testing

- Staff access control: A customer attempting to access the staff dashboard was blocked, showing that the restriction worked for this case.

- CSRF protection: A POST request sent without a CSRF token was rejected with 403 Forbidden.

- SQL injection: A code review of the views confirmed that Django's ORM is used. No SQL injection attack test was carried out.

- Cross-site scripting (XSS): A ticket title containing script-like content was displayed by Django as escaped text.

- Static analysis (Bandit SAST): Bandit identified no issues in the 308 lines of code scanned.

## Project Structure

```text
SecureHelpdesk/
│
├── helpdesk/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── tickets/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   └── tickets/
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── create_ticket.html
│       ├── my_tickets.html
│       └── staff_dashboard.html
│
├── static/
│   └── style.css
│
├── .gitignore
├── manage.py
├── requirements.txt
├── bandit-report.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anandhu14/SecureHelpdesk.git
```

### 2. Open the project directory

```bash
cd SecureHelpdesk
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

Generate a Django secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Add the generated key to `.env`:

```text
DJANGO_SECRET_KEY=your-generated-secret-key
```

Do not upload the `.env` file to GitHub.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application:

- Main application: http://127.0.0.1:8000/
- Registration: http://127.0.0.1:8000/register/
- Login: http://127.0.0.1:8000/login/
- Django Admin: http://127.0.0.1:8000/admin/

## Database

SQLite is currently used as the development database.

Database migrations are included in the repository. Running `python manage.py migrate` creates the required database tables.

## Current Project Status

## Current Project Status

The core Secure Helpdesk application has been implemented, including user authentication and Create, Read, Update and Delete (CRUD) operations for support tickets.

The application has undergone security testing, and the technical report and video presentation have been completed.

## Project Deliverables

- Secure Helpdesk web application
- Technical report completed
- Video presentation completed
- Security testing documented
- GitHub repository maintained with project progress

## GitHub Repository

https://github.com/Anandhu14/SecureHelpdesk