# 🏔️ TrekMate – Trekking Management Application

TrekMate is a full-stack web application designed to simplify and manage trekking activities. 
The application provides separate dashboards and functionalities for Admins, Staff members, 
and Trekkers.

It allows administrators to manage treks and staff, staff members to manage assigned treks 
and trekkers, and trekkers to browse, book, pay for, and review trekking experiences.

---

## 📌 Features

### 👨‍💼 Admin

- Admin Login
- Admin Dashboard
- Create, Update and Delete Treks
- Upload and Delete Trek Images
- Create Staff Accounts
- Delete Staff Accounts
- Assign Staff to Treks
- Unassign Staff from Treks
- View All Bookings
- Approve Bookings
- Reject Bookings
- View Payment Information
- Payment Reports
- Notifications
- Staff management

---

### 🧑‍🏫 Staff

- Staff Login
- Staff Dashboard
- View Assigned Treks
- View Trek Details
- Update Trek Status
- View Trekkers registered for assigned treks
- View Staff Bookings
- Manage Staff Profile
- Update Availability
- Add Trek History
- View Trek History
- Notifications
- Email notifications for important activities

---

### 🧑‍🎒 Trekker

- Trekker Registration
- Trekker Login
- Trekker Dashboard
- Browse Available Treks
- View Trek Details
- Book a Trek
- Cancel Booking
- Make Payment
- View Payment History
- View My Bookings
- Add Reviews
- View Trek History
- Manage Profile
- Notifications

---

## 🛠️ Technology Stack

### Frontend

- Vue.js 3
- Vite
- Pinia
- Vue Router
- Bootstrap
- HTML
- CSS
- JavaScript

### Backend

- Python
- Flask
- Flask-RESTful
- SQLAlchemy
- Flask-JWT-Extended
- Flask-CORS
- Flask-Mail

### Database

- SQLite

### Background Processing

- Redis
- Celery

### Email Testing

- Mailpit

---

## 🔐 Authentication

TrekMate uses JWT (JSON Web Token) based authentication.

After login, a JWT token is generated and used to authenticate protected API requests.

Role-based access control is implemented for:

- Admin
- Staff
- Trekker

Each role can access only the APIs and features permitted for that role.

---

## 📧 Email Notifications

TrekMate uses Celery and Redis for asynchronous email processing.

Mailpit is used as a local SMTP testing server.

Examples of email notifications include:

- Staff account creation
- Staff assignment
- Staff unassignment
- Staff deletion
- Booking approval
- Booking rejection

---

## 🔔 Notifications

The application contains an in-app notification system for Staff and Trekkers.

Notifications include:

- Booking updates
- Staff assignment updates
- Account-related updates
- Trek-related updates

Users can view notifications and mark them as read.

---

## 🚀 Installation & Setup

### Prerequisites

Make sure the following are installed on your system:

- Python 3
- Node.js and npm
- Redis
- Mailpit
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Khushi-s22/Trekking-Management-Application-V2.git
cd Trekking-Management-Application-V2
```

### 2. Start Redis

```bash
sudo service redis-server start
```

Verify Redis is running:

```bash
redis-cli ping
```

Expected output:

```text
PONG
```

### 3. Start Mailpit

Open a separate terminal and run:

```bash
mailpit
```

Mailpit Web UI:

http://localhost:8025

### 4. Setup Backend

Open a terminal:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask backend:

```bash
python3 app.py
```

### 5. Start Celery Worker

Open another terminal in the project directory:

```bash
cd backend
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Start the Celery worker:

```bash
celery -A celery_app.celery worker --loglevel=info
```

### 6. Setup Frontend

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the Vue development server:

```bash
npm run dev
```

Open the URL provided by Vite in your browser.

---

## ▶️ Running the Application

The following services must be running simultaneously:

| Service | Command |
|---|---|
| Redis | `sudo service redis-server start` |
| Mailpit | `mailpit` |
| Flask Backend | `python3 app.py` |
| Celery Worker | `celery -A celery_app.celery worker --loglevel=info` |
| Frontend | `npm run dev` |


