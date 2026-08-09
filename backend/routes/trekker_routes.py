
from flask_restful import Resource
from flask import request
from models import db, User , Staff, Treks, Bookings, Trekker ,Trek_History ,Notification , Trek_Reviews ,Payments
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import ( get_jwt_identity, jwt_required, get_jwt)



class TrekkerDashboard(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "trekker":
            return {
                "message": "Access Denied"
            },403


        user_id = int(get_jwt_identity())

        trekker = Trekker.query.filter_by(
            user_id=user_id
        ).first()

        if not trekker:
            return {
                "message": "Trekker profile not found"
            },404


        # Total Bookings
        total_bookings = Bookings.query.filter_by(
            trekker_id=trekker.id
        ).count()


        # Pending Bookings
        pending_bookings = Bookings.query.filter_by(
            trekker_id=trekker.id,
            booking_status="pending"
        ).count()


        # Confirmed Bookings
        confirmed_bookings = Bookings.query.filter_by(
            trekker_id=trekker.id,
            booking_status="confirmed"
        ).count()

        #completed Treks
        completed_treks = Bookings.query.join(
            Treks,
            Bookings.trek_id == Treks.id).filter(
            Bookings.trekker_id == trekker.id,
            Treks.trek_status == "completed"
            ).count()

        # Total Payments
        total_payments = Payments.query.join(
            Bookings,
            Payments.booking_id == Bookings.id
        ).filter(
            Bookings.trekker_id == trekker.id,
            Payments.payment_status == "paid"
        ).count()

        #upcoming Treks
        upcoming_treks = Bookings.query.join(
            Treks,
            Bookings.trek_id == Treks.id).filter(
            Bookings.trekker_id == trekker.id,
            Treks.trek_status == "upcoming"
            ).count()

        #ongoing TReks 
        ongoing_treks = Bookings.query.join(
            Treks,
            Bookings.trek_id == Treks.id).filter(
            Bookings.trekker_id == trekker.id,
            Treks.trek_status == "ongoing"
            ).count()

        # Unread Notifications
        unread_notifications = Notification.query.filter_by(
            trekker_id=trekker.id,
            is_read=False
        ).count()


        return {
            "message": "Dashboard fetched successfully",
            "dashboard": {
                "total_bookings": total_bookings,
                "pending_bookings": pending_bookings,
                "confirmed_bookings": confirmed_bookings,
                "completed_treks": completed_treks,
                "total_payments": total_payments,
                "unread_notifications": unread_notifications ,
                "ongoing_treks":ongoing_treks,
                "upcoming_treks":upcoming_treks
            }

        },200

class UpdateTrekkerProfile(Resource):

    @jwt_required()
    def put(self):

        claims = get_jwt()

        if claims["role"] != "trekker":
            return {
                "message": "Access Denied"
            },403

        user_id = int(get_jwt_identity())

        user = User.query.get(user_id)

        if not user:
            return {
                "message": "User not found"
            },404

        trekker = Trekker.query.filter_by(user_id=user_id).first()

        if not trekker:
            return {
                "message": "Trekker profile not found"
            },404


        data = request.get_json()


        # User Table

        if data.get("email"):
            user.email = data.get("email")

        if data.get("password"):
            user.password = generate_password_hash(
                data.get("password")
            )


        # Trekker Table

        trekker.trekker_name = data.get("trekker_name",trekker.trekker_name)
        trekker.phone_no = data.get("phone_no",trekker.phone_no)
        trekker.gender = data.get("gender",trekker.gender)
        trekker.age = data.get( "age", trekker.age)
        trekker.address = data.get("address",trekker.address )
        trekker.medical_issue = data.get("medical_issue", trekker.medical_issue)
        trekker.emergency_contact = data.get("emergency_contact",trekker.emergency_contact)

        try:

            db.session.commit()

            return {
                "message": "Profile updated successfully"
            },200

        except Exception:
            db.session.rollback()
        
            return {
                    "message": "Database Error"
                },500

class BookTrek(Resource):

    @jwt_required()
    def post(self):

        claims = get_jwt()

        if claims["role"] != "trekker":
            return {
                "message": "Access Denied"
            },403


        user_id = int(get_jwt_identity())


        trekker = Trekker.query.filter_by(user_id=user_id).first()


        if not trekker:
            return {
                "message": "Trekker not found"
            },404


        data = request.get_json()


        trek = Treks.query.get(data.get("trek_id"))


        if not trek:
            return {
                "message": "Trek not found"
            },404


        # Trek should be open

        if trek.status != "open":
            return {
                "message": "Booking is closed for this trek"
            },400


        total_people = data.get("total_people")


        if total_people <= 0:
            return {
                "message": "Total people must be greater than zero"
            },400


        # Check available slots

        if trek.available_slots < total_people:
            return {
                "message": "Not enough slots available"
            },400

        try:

            booking = Bookings(

                total_people=total_people,

                booking_status="pending",

                booking_payment_status="unpaid",

                trekker_id=trekker.id,

                trek_id=trek.id

            )


            trek.available_slots -= total_people


            db.session.add(booking)
            db.session.commit()

            return {
                "message":"Trek booked successfully",
                "booking_id":booking.id
            },201

        except Exception:
        
            db.session.rollback()
        
            return {
                "message": "Database Error"
            },500


class AddReview(Resource):

    @jwt_required()
    def post(self):

        claims = get_jwt()

        if claims["role"] != "trekker":
            return {
                "message": "Access Denied"
            },403

        user_id = int(get_jwt_identity())


        trekker = Trekker.query.filter_by(user_id=user_id).first()

        if not trekker:
            return {
                "message": "Trekker not found"
            },404


        data = request.get_json()

        trek = Treks.query.get(data.get("trek_id"))

        if not trek:
            return {
                "message": "Trek not found"
            },404


        # Check if trekker has booked this trek
        booking = Bookings.query.filter_by( trekker_id=trekker.id, trek_id=trek.id).first()

        if not booking:
            return {
                "message": "You can review only booked treks"
            },400


        # Rating validation
        rating = data.get("rating")

        if rating < 1 or rating > 10:
            return {
                "message": "Rating must be between 1 and 10"
            },400

        try:

            review = Trek_Reviews(

                rating=rating,
                comment=data.get("comment"),
                trekker_id=trekker.id,
                trek_id=trek.id
            )


            db.session.add(review)
            db.session.commit()

            return {
                "message":"Review added successfully"
            },201

        except Exception:

            db.session.rollback()

            return {
                "message": "Database Error"
            },500


class TrekHistory(Resource):
    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "trekker":
            return {
                "message": "Access Denied"
            },403


        user_id = int(get_jwt_identity())


        trekker = Trekker.query.filter_by(user_id=user_id ).first()


        if not trekker:
            return {
                "message": "Trekker not found"
            },404


        history = Trek_History.query.filter_by( trekker_id=trekker.id).all()


        history_list = []


        for trek_history in history:

            trek = Treks.query.get(trek_history.trek_id)

            staff = Staff.query.get(trek_history.staff_id)

            history_list.append({

                "history_id": trek_history.id,
                "trek_name": trek.trek_name if trek else None,
                "location": trek.location if trek else None,
                "staff_name": staff.staff_name if staff else None,
                "completed_on": trek_history.completed_on,
                "feedback": trek_history.feedback

            })

        return {
            "message": "Trek history fetched successfully",

            "history": history_list

        },200


