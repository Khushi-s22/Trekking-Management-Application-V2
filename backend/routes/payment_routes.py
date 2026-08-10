from flask_restful import Resource
from flask import request
from flask_jwt_extended import jwt_required, get_jwt ,get_jwt_identity

from models import db , Payments, Bookings, Trekker, Treks, User

class GetAllPayments(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403


        payments = Payments.query.all()

        payment_list = []


        for payment in payments:

            booking = Bookings.query.get(payment.booking_id)

            trekker = Trekker.query.get(booking.trekker_id)

            trek = Treks.query.get(booking.trek_id)

            user = User.query.get(trekker.user_id)


            payment_list.append({

                "payment_id": payment.id,

                "trekker_name": trekker.trekker_name,
                "trekker_email": user.email,

                "trek_name": trek.trek_name,

                "amount": payment.amount,

                "payment_method": payment.payment_method,

                "payment_status": payment.payment_status,

                "paid_at": payment.paid_at.isoformat()
                    if payment.paid_at else None

            })


        return {
            "message": "Payments fetched successfully",
            "payments": payment_list
        }, 200

class PaymentReport(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403


        total_payments = Payments.query.count()
        successful_payments = Payments.query.filter_by(payment_status="paid").count()
        failed_payments = Payments.query.filter_by(payment_status="failed").count()
        pending_payments = Payments.query.filter_by(payment_status="pending").count()

        total_revenue = sum(
            payment.amount
            for payment in Payments.query.filter_by(
                payment_status="paid"
            ).all()
        )


        return {
            "message": "Payment report generated successfully",

            "report": {
                "total_payments": total_payments,
                "successful_payments": successful_payments,
                "failed_payments": failed_payments,
                "pending_payments": pending_payments,
                "total_revenue": total_revenue
            }

        }, 200
 #=================== Trekker's Routes =================

class MakePayment(Resource):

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

        booking = Bookings.query.get(
            data.get("booking_id")
        )

        if not booking:
            return {
                "message": "Booking not found"
            },404

        # Check ownership
        if booking.trekker_id != trekker.id:
            return {
                "message": "You cannot pay for this booking"
            },403

        # Check if already paid
        if booking.booking_payment_status == "paid":
            return {
                "message": "Payment already completed"
            },400

        trek = Treks.query.get(booking.trek_id)

        try:

            payment = Payments(

                amount=trek.price * booking.total_people,
                payment_method=data.get("payment_method"),
                payment_status="paid",
                booking_id=booking.id
            )


            booking.booking_payment_status = "paid"

            db.session.add(payment)

            db.session.commit()

            return {

                "message":"Payment successful",
                "payment_id":payment.id,
                "amount":payment.amount
            },201
        
        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500


class PaymentHistory(Resource):
    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "trekker":
            return {
                "message": "Access Denied"
            },403


        user_id = int(get_jwt_identity())


        trekker = Trekker.query.filter_by( user_id=user_id).first()


        if not trekker:
            return {
                "message": "Trekker not found"
            },404


        bookings = Bookings.query.filter_by(trekker_id=trekker.id).all()


        payment_list = []


        for booking in bookings:

            payment = Payments.query.filter_by(booking_id=booking.id).first()

            if payment:

                trek = Treks.query.get(booking.trek_id)

                payment_list.append({

                    "payment_id": payment.id,
                    "booking_id": booking.id,
                    "trek_name": trek.trek_name if trek else None,
                    "amount": payment.amount,
                    "payment_method": payment.payment_method,
                    "payment_status": payment.payment_status,
                    "paid_at": (
                        payment.paid_at.isoformat()
                        if payment.paid_at
                        else None
                    ),
                    

                })


        return {

            "message": "Payment history fetched successfully",
            "payments": payment_list
        },200