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


