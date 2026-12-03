# Job Portal System

A web-based Job Portal application developed using Python and Django. It allows users to browse job opportunities, search and filter jobs, view job details, and submit job applications.

## 🚀 Live Demo

**Live Website:** https://job-portal-system-h661.onrender.com

**Admin Panel:** https://job-portal-system-h661.onrender.com/admin/

## 🚀 Features

- Job Listing – Display available job opportunities.
- Job Details – View complete job descriptions and requirements.
- Job Application – Apply for jobs using an application form.
- Form Validation – Validate applicant details and 10-digit phone numbers.
- Job Search – Search jobs by title or company name.
- Location Filter – Filter jobs based on location.
- Pagination – Display jobs across multiple pages.
- Email Notification – Email notification functionality for job applications.
- Admin Panel – Manage jobs and applications.
- Admin Dashboard – View total jobs, total applications, latest jobs, and recent applications.

## 🛠️ Technologies Used

**Frontend**
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

**Backend**
- Python
- Django

**Database**
- SQLite

**Tools**
- Visual Studio Code
- Git
- GitHub

## 📂 Project Structure

```text
Job-Portal-System/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── static/
│       ├── css/
│       └── js/
│
├── jobs/
│   ├── migrations/
│   ├── templates/
│   │   ├── admin/
│   │   └── jobs/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/JayanthDev05/Job-Portal-System.git
```

2. Navigate to the project folder:

```bash
cd Job-Portal-System
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```bash
venv\Scripts\activate
```

5. Install the required packages:

```bash
pip install -r requirements.txt
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Create an admin account:

```bash
python manage.py createsuperuser
```

8. Start the development server:

```bash
python manage.py runserver
```

9. Open the application:

```text
http://127.0.0.1:8000/
```

## 🔐 Admin Access

Admin Panel:

```text
http://127.0.0.1:8000/admin/
```

Custom Admin Dashboard:

```text
http://127.0.0.1:8000/dashboard/
```

Login using your Django superuser credentials.

## 👩‍💻 Developer

**Jayanthi**

B.E. Computer Science and Engineering

GitHub: https://github.com/JayanthDev05

## 📌 Project Status

Development completed. GitHub repository uploaded. Deployment is planned.


