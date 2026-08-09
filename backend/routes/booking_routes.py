from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt ,get_jwt_identity
from models import db, Bookings, Trekker, Treks, User

#+============================  Admin's Booking API's ==============================================

class GetAllBookings(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403


        bookings = Bookings.query.all()

        booking_list = []


        for booking in bookings:

            trekker = Trekker.query.get(booking.trekker_id)
            trek = Treks.query.get(booking.trek_id)


            user = User.query.get(trekker.user_id)


            booking_list.append({

                "booking_id": booking.id,

                "trekker_name": trekker.trekker_name,
                "trekker_email": user.email,

                "trek_name": trek.trek_name,

                "total_people": booking.total_people,

                "booking_date": booking.booking_date,

                "booking_status": booking.booking_status,

                "payment_status": booking.booking_payment_status

            })


        return {
            "message": "Bookings fetched successfully",
            "bookings": booking_list
        },200

class ApproveBooking(Resource):

    @jwt_required()
    def put(self, booking_id):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message":"Access Denied"
            },403


        booking = Bookings.query.get(booking_id)


        if not booking:
            return {
                "message":"Booking not found"
            },404


        booking.booking_status = "confirmed"

        try:

            db.session.commit()

            return {
                "message":"Booking approved successfully"
            },200
        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500

class RejectBooking(Resource):

    @jwt_required()
    def put(self, booking_id):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message":"Access Denied"
            },403


        booking = Bookings.query.get(booking_id)


        if not booking:
            return {
                "message":"Booking not found"
            },404


        booking.booking_status = "cancelled"

        try:

            db.session.commit()

            return {
                "message":"Booking rejected successfully"
            },200
        
        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500


#======= Trekker's Booking Route ============

class MyBookings(Resource):

    @jwt_required()
    def get(self):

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


        bookings = Bookings.query.filter_by(
            trekker_id=trekker.id
        ).all()


        if not bookings:
            return {
                "message": "No bookings found"
            },200


        booking_list = []


        for booking in bookings:

            trek = Treks.query.get(
                booking.trek_id
            )


            booking_list.append({

                "booking_id": booking.id,

                "trek_name": trek.trek_name if trek else None,

                "location": trek.location if trek else None,

                "total_people": booking.total_people,

                "booking_date": booking.booking_date,

                "booking_status": booking.booking_status,

                "payment_status": booking.booking_payment_status

            })

        return {

            "message": "Bookings fetched successfully",
            "bookings": booking_list

        },200


class CancelBooking(Resource):

    @jwt_required()
    def delete(self, booking_id):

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


        booking = Bookings.query.get(booking_id)


        if not booking:
            return {
                "message": "Booking not found"
            },404


        # Check ownership
        if booking.trekker_id != trekker.id:
            return {
                "message": "You cannot cancel this booking"
            },403


        if booking.booking_status == "cancelled":
            return {
                "message": "Booking is already cancelled"
            },400


        trek = Treks.query.get(booking.trek_id)

        if trek:
            trek.available_slots += booking.total_people


        booking.booking_status = "cancelled"

        try:

            db.session.commit()

            return {
                "message": "Booking cancelled successfully"
            },200

        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500