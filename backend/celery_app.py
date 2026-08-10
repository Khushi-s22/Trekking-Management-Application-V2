from celery import Celery
from flask import Flask
from flask_mail import Mail, Message


celery = Celery(
    "trekmate",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)


flask_app = Flask(__name__)

flask_app.config["MAIL_SERVER"] = "localhost"
flask_app.config["MAIL_PORT"] = 1025
flask_app.config["MAIL_USE_TLS"] = False
flask_app.config["MAIL_USE_SSL"] = False
flask_app.config["MAIL_DEFAULT_SENDER"] = "noreply@trekmate.com"

mail = Mail(flask_app)


@celery.task
def send_staff_assignment_email(
    staff_email,
    staff_name,
    trek_name,
    location
):

    with flask_app.app_context():

        message = Message(
            subject="New Trek Assigned - TrekMate",
            recipients=[staff_email],
            body=f"""
Hello {staff_name},

You have been assigned a new trek in TrekMate.

Trek: {trek_name}
Location: {location}

Please login to your TrekMate Staff Dashboard
to view the trek details.

Regards,
TrekMate Team
"""
        )

        mail.send(message)

        return "Staff assignment email sent successfully"


@celery.task
def send_staff_unassignment_email(
    staff_email,
    staff_name,
    trek_name,
    location
):

    with flask_app.app_context():

        message = Message(
            subject="Trek Assignment Removed - TrekMate",
            recipients=[staff_email],
            body=f"""
Hello {staff_name},

You have been unassigned from the following trek:

Trek: {trek_name}
Location: {location}

Please check your TrekMate Staff Dashboard for updated assignments.

Regards,
TrekMate Team
"""
        )

        mail.send(message)

        return "Staff unassignment email sent successfully"


@celery.task
def send_staff_welcome_email(
    staff_email,
    staff_name,
    password
):

    with flask_app.app_context():

        message = Message(
            subject="Welcome to TrekMate - Staff Account Created",
            recipients=[staff_email],
            body=f"""
Hello {staff_name},

Your TrekMate Staff account has been created successfully.

Login Email: {staff_email}
Password: {password}

Please use these credentials to login to your Staff Dashboard.

Regards,
TrekMate Team
"""
        )

        mail.send(message)

        return "Staff welcome email sent successfully"


@celery.task
def send_staff_deleted_email(staff_email, staff_name):

    with flask_app.app_context():

        message = Message(
            subject="TrekMate Staff Account Deleted",
            recipients=[staff_email],
            body=f"""
Hello {staff_name},

Your TrekMate Staff account has been deleted by the administrator.

You will no longer be able to login to the TrekMate Staff Dashboard.

Regards,
TrekMate Team
"""
        )

        mail.send(message)

        return "Staff deletion email sent successfully"

@celery.task
def send_booking_approved_email(
    trekker_email,
    trekker_name,
    trek_name
):

    with flask_app.app_context():

        message = Message(
            subject="Trek Booking Confirmed - TrekMate",
            recipients=[trekker_email],
            body=f"""
Hello {trekker_name},

Great news!

Your trek booking has been confirmed.

Trek: {trek_name}

You can login to your TrekMate account
to view your booking details.

Regards,
TrekMate Team
"""
        )

        mail.send(message)

        return "Booking approval email sent successfully"


@celery.task
def send_booking_rejected_email(
    trekker_email,
    trekker_name,
    trek_name
):

    with flask_app.app_context():

        message = Message(
            subject="Trek Booking Rejected - TrekMate",
            recipients=[trekker_email],
            body=f"""
Hello {trekker_name},

Unfortunately, your trek booking has been rejected.

Trek: {trek_name}

Please login to your TrekMate account
for more details.

Regards,
TrekMate Team
"""
        )

        mail.send(message)

        return "Booking rejection email sent successfully"