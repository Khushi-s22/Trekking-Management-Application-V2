from flask_restful import Resource
from flask import request
from models import db, User , Staff, Treks, Bookings, Trekker ,Trek_History ,Notification
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import ( get_jwt_identity, jwt_required, get_jwt)


class StaffDashboard(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            },403


        user_id = int(get_jwt_identity())

        staff = Staff.query.filter_by(
            user_id=user_id
        ).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            },404


        # Assigned Treks
        assigned_treks = Treks.query.filter_by(
            staff_id=staff.id
        ).count()


        # Upcoming Treks
        upcoming_treks = Treks.query.filter_by(
            staff_id=staff.id,
            trek_status="upcoming"
        ).count()


        # Ongoing Treks
        ongoing_treks = Treks.query.filter_by(
            staff_id=staff.id,
            trek_status="ongoing"
        ).count()


        # Completed Treks
        completed_treks = Treks.query.filter_by(
            staff_id=staff.id,
            trek_status="completed"
        ).count()


        # Total Trekkers
        total_trekkers = Bookings.query.join(
            Treks,
            Bookings.trek_id == Treks.id
        ).filter(
            Treks.staff_id == staff.id ,
            Bookings.booking_status == "confirmed"
        ).count()


        # Unread Notifications
        unread_notifications = Notification.query.filter_by(
            staff_id=staff.id,
            is_read=False
        ).count()


        return {

            "message": "Dashboard fetched successfully",
            "dashboard": {
                "assigned_treks": assigned_treks,
                "upcoming_treks": upcoming_treks,
                "ongoing_treks": ongoing_treks,
                "completed_treks": completed_treks,
                "total_trekkers": total_trekkers,
                "unread_notifications": unread_notifications
            }

        },200

class UpdateStaffProfile(Resource):

    @jwt_required()
    def put(self):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            }, 403


        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)

        if not user:
            return {
                "message": "User not found"
            }, 404

        staff = Staff.query.filter_by(user_id=user_id).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            },404

        
        data = request.get_json()

        # Update email
        if data.get("email"):
            user.email = data.get("email")


        # Update password
        if data.get("password"):
            user.password = generate_password_hash(data.get("password"))

        staff.phone_no = data.get("phone_no",staff.phone_no)
        staff.gender = data.get("gender",staff.gender)
        staff.age = data.get("age",staff.age)
        staff.address = data.get("address",staff.address)
        staff.experience = data.get( "experience",staff.experience)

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

class MyTreks(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            }, 403


        user_id = int(get_jwt_identity())


        staff = Staff.query.filter_by(user_id=user_id).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            }, 404

        treks = Treks.query.filter_by(staff_id=staff.id).all()

        if not treks:
            return {
                "message": "No treks assigned yet"
            }, 404

        trek_list = []

        for trek in treks:

            trek_list.append({
                "trek_id": trek.id,
                "trek_name": trek.trek_name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "available_slots": trek.available_slots,
                "start_date": (
                    trek.start_date.strftime("%d-%m-%Y")
                    if trek.start_date else None
                ),
                "end_date": (
                    trek.end_date.strftime("%d-%m-%Y")
                    if trek.end_date else None
                ),
                "status": trek.status,
                "trek_status": trek.trek_status
            })


        return {
            "message": "Assigned treks fetched successfully",
            "treks": trek_list
        }, 200

class StaffTrekDetails(Resource):

    @jwt_required()
    def get(self, trek_id):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            }, 403

        user_id = int(get_jwt_identity())

        staff = Staff.query.filter_by(
            user_id=user_id
        ).first()


        if not staff:
            return {
                "message": "Staff profile not found"
            }, 404

        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            },404

        # Check assigned staff
        if trek.staff_id != staff.id:
            return {
                "message": "You are not assigned to this trek"
            },403

        return {

            "message": "Trek details fetched successfully",

            "trek": {
                "trek_id": trek.id,
                "trek_name": trek.trek_name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "available_slots": trek.available_slots,
                "price": trek.price,
                "description": trek.trek_description,
                "start_date": str(trek.start_date) if trek.start_date else None,
                "end_date": str(trek.end_date) if trek.end_date else None,
                "status": trek.status,
                "trek_status": trek.trek_status,
                "created_at": str(trek.created_at) if trek.created_at else None
            }
        },200

class UpdateTrekStatus(Resource):

    @jwt_required()
    def put(self, trek_id):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            }, 403


        user_id = int(get_jwt_identity())

        staff = Staff.query.filter_by(user_id=user_id).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            },404

        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            },404

        # Check staff assigned to this trek
        if trek.staff_id != staff.id:
            return {
                "message": "You are not assigned to this trek"
            },403

        data = request.get_json()

        new_status = data.get("trek_status")

        if not new_status:
            return {
                "message": "Trek status is required"
            },400

        allowed_status = [
            "upcoming",
            "ongoing",
            "completed"
        ]

        if new_status not in allowed_status:
            return {
                "message": "Invalid trek status"
            },400

        trek.trek_status = new_status

        try:

            db.session.commit()

            return {
                "message": "Trek status updated successfully",
                "trek_status": trek.trek_status
            },200

        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500

#View Trekkers of Assigned Trek AP
class TrekkerList(Resource):

    @jwt_required()
    def get(self, trek_id):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            }, 403

        user_id = int(get_jwt_identity())

        staff = Staff.query.filter_by(
            user_id=user_id
        ).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            }, 404

        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            }, 404

        # Check assigned staff
        if trek.staff_id != staff.id:
            return {
                "message": "You are not assigned to this trek"
            }, 403

        bookings = Bookings.query.filter_by(
            trek_id=trek_id,
            booking_status="confirmed"
        ).all()

        trekker_list = []

        for booking in bookings:

            trekker = Trekker.query.get(
                booking.trekker_id
            )

            if not trekker:
                continue

            user = User.query.get(
                trekker.user_id
            )

            trekker_list.append({

                "booking_id": booking.id,

                "trekker_id": trekker.id,

                "name": trekker.trekker_name,

                "email": user.email if user else None,

                "phone": trekker.phone_no,

                "gender": trekker.gender,

                "age": trekker.age,

                "address": trekker.address,

                "medical_issue": trekker.medical_issue,

                "emergency_contact": trekker.emergency_contact,

                "total_people": booking.total_people,

                "booking_date":
                    booking.booking_date.isoformat()
                    if booking.booking_date else None,

                "booking_status": booking.booking_status,

                "payment_status":
                    booking.booking_payment_status

            })

        return {

            "message": "Trekkers fetched successfully",

            "trek_name": trek.trek_name,

            "trekkers": trekker_list

        }, 200

class AddTrekHistory(Resource):

    @jwt_required()
    def post(self):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            },403

        user_id = int(get_jwt_identity())

        staff = Staff.query.filter_by(user_id=user_id).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            },404

        data = request.get_json()

        trek_id = data.get("trek_id")
        trekker_id = data.get("trekker_id")
        completed_on = data.get("completed_on")
        feedback = data.get("feedback")

        if not trek_id or not trekker_id:
            return {
                "message": "Trek id and Trekker id are required"
            },400

        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            },404

        # Check staff assigned to this trek

        if trek.staff_id != staff.id:
            return {
                "message": "You are not assigned to this trek"
            },403

        try:

            history = Trek_History(

                completed_on = completed_on,
                feedback = feedback,
                trekker_id = trekker_id,
                trek_id = trek_id,
                staff_id = staff.id
            )

            db.session.add(history)
            db.session.commit()

            return {
                "message": "Trek history added successfully",
                "history": {
                    "history_id": history.id,
                    "trek_id": history.trek_id,
                    "trekker_id": history.trekker_id,
                    "staff_id": history.staff_id,
                    "completed_on": history.completed_on,
                    "feedback": history.feedback
                }
            },201

        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500

class UpdateAvailability(Resource):

    @jwt_required()
    def put(self):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            },403

        user_id = int(get_jwt_identity())

        staff = Staff.query.filter_by(user_id=user_id).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            },404

        data = request.get_json()

        if "is_available" not in data:
            return {
                "message": "Availability status is required"
            },400

        staff.is_available = data["is_available"]

        try:

            db.session.commit()

            return {
                "message": "Availability updated successfully",
                "is_available": staff.is_available
            },200

        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500

class StaffTrekHistory(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            }, 403


        user_id = int(get_jwt_identity())

        staff = Staff.query.filter_by(user_id=user_id).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            }, 404

        history = Trek_History.query.filter_by( staff_id=staff.id).all()

        if not history:
            return {
                "message": "No trek history found"
            }, 200

        history_list = []

        for trek_history in history:

            trek = Treks.query.get(
                trek_history.trek_id
            )

            history_list.append({
                "history_id": trek_history.id,
                "trek_id": trek_history.trek_id,
                "trek_name": trek.trek_name if trek else None,
                "trekker_id": trek_history.trekker_id,
                "completed_on": trek_history.completed_on,
                "feedback": trek_history.feedback
            })

        return {
            "message": "Trek history fetched successfully",
            "trek_history": history_list
        }, 200


class StaffBookings(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "staff":
            return {
                "message": "Access Denied"
            }, 403

        user_id = int(get_jwt_identity())

        # Logged-in staff
        staff = Staff.query.filter_by(
            user_id=user_id
        ).first()

        if not staff:
            return {
                "message": "Staff profile not found"
            }, 404

        # Staff ke assigned treks
        treks = Treks.query.filter_by(
            staff_id=staff.id
        ).all()

        if not treks:
            return {
                "message": "No treks assigned yet",
                "bookings": []
            }, 200

        trek_ids = [trek.id for trek in treks]

        # Sirf assigned treks ki bookings
        bookings = Bookings.query.filter(
            Bookings.trek_id.in_(trek_ids)
        ).all()

        booking_list = []

        for booking in bookings:

            trek = Treks.query.get(
                booking.trek_id
            )

            trekker = Trekker.query.get(
                booking.trekker_id
            )

            if not trekker:
                continue

            user = User.query.get(
                trekker.user_id
            )

            booking_list.append({

                "booking_id": booking.id,

                "trek_id": trek.id,

                "trek_name": trek.trek_name,

                "trekker_id": trekker.id,

                "trekker_name": trekker.trekker_name,

                "trekker_email": user.email if user else None,

                "total_people": booking.total_people,

                "booking_date": (
                    booking.booking_date.isoformat()
                    if booking.booking_date
                    else None
                ),

                "booking_status": booking.booking_status,

                "payment_status": booking.booking_payment_status

            })

        return {

            "message": "Staff bookings fetched successfully",

            "total_bookings": len(booking_list),

            "bookings": booking_list

        }, 200