from flask_restful import Resource
from flask import request ,current_app
from models import db, User , Staff, Treks, Bookings, Payments , Trekker  , Trek_Image , Notification
from werkzeug.security import generate_password_hash
from flask_jwt_extended import (  jwt_required, get_jwt)
from werkzeug.utils import secure_filename
import os
from celery_app import send_staff_assignment_email
from celery_app import send_staff_unassignment_email
from celery_app import send_staff_welcome_email , send_staff_deleted_email


class AdminDashboard(Resource):

    @jwt_required()
    def get(self):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403

        dashboard_data = {

            # Users
            "total_users": User.query.count(),
            "total_trekkers": Trekker.query.count(),
            "total_staff": Staff.query.count(),

            # Treks
            "total_treks": Treks.query.count(),
            "upcoming_treks": Treks.query.filter_by(trek_status="upcoming").count(),
            "ongoing_treks": Treks.query.filter_by(trek_status="ongoing").count(),
            "completed_treks": Treks.query.filter_by(trek_status="completed").count(),

            # Bookings
            "total_bookings": Bookings.query.count(),
            "pending_bookings": Bookings.query.filter_by(booking_status="pending").count(),
            "confirmed_bookings": Bookings.query.filter_by(booking_status="confirmed").count(),
            "cancelled_bookings": Bookings.query.filter_by(booking_status="cancelled").count(),

            # Payments
            "successful_payments": Payments.query.filter_by(payment_status="paid").count(),
            "failed_payments": Payments.query.filter_by(payment_status="failed").count(),
            "pending_payments": Payments.query.filter_by(payment_status="pending").count(),

            # Revenue
            "total_revenue": sum(
                payment.amount
                for payment in Payments.query.filter_by(
                    payment_status="paid"
                ).all()
            )

        }

        return {
            "message": "Dashboard loaded successfully",
            "data": dashboard_data
        }, 200


        
class CreateStaff(Resource):

    @jwt_required()
    def post(self):

        # Check Admin
        claims = get_jwt()
        print("CLAIMS:", claims)

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403

        data = request.get_json()

        print("DATA:", data)

        email = data.get("email")
        password = data.get("password")
        staff_name = data.get("staff_name")
        phone_no = data.get("phone_no")
       
     
        # Required fields
        if not email or not password or not staff_name or not phone_no:
            return {
                "message": "All required fields must be provided"
            }, 400

        # Check existing email
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return {
                "message": "Email already exists"
            }, 400

        # Hash Password
        hashed_password = generate_password_hash(password)

        try:

            # Create User
            new_user = User(
                email=email,
                password=hashed_password,
                role="staff"
            )

            db.session.add(new_user)
            db.session.flush()


            # Create Staff Profile
            new_staff = Staff(
                staff_name=staff_name,
                phone_no=phone_no,
                user_id=new_user.id
            )

            db.session.add(new_staff)
            db.session.commit()

            notification = Notification(
                message = " Your TrekMate staff account has been created successfully.",
                staff_id = new_staff.id
            )

            db.session.add(notification)
            db.session.commit()

            send_staff_welcome_email.delay(
                email,
                staff_name,
                password
            )


            return {
                "message": "Staff created successfully",
                "staff_id": new_staff.id
            },201


        except Exception:

            db.session.rollback()

            return {
                "message": "Database Error"
            },500

class DeleteStaff(Resource):

    @jwt_required()
    def delete(self, staff_id):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403

        staff = Staff.query.get(staff_id)

        if not staff:
            return {
                "message": "Staff not found"
            }, 404

        user = User.query.get(staff.user_id)

        try:

            # Save email before deleting user
            staff_email = user.email if user else None
            staff_name = staff.staff_name


            # Delete staff
            db.session.delete(staff)

            # Delete user
            if user:
                db.session.delete(user)

            db.session.commit()


            # Send deletion email
            if staff_email:

                send_staff_deleted_email.delay(
                    staff_email,
                    staff_name
                )


            return {
                "message": "Staff deleted successfully"
            }, 200


        except Exception as e:

            db.session.rollback()

            print("Delete Staff Error:", e)

            return {
                "message": "Database Error"
            }, 500

class GetAllStaff(Resource):
    @jwt_required()
    def get(self):

        # Check Admin
        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403

        all_staff = Staff.query.all()

        staff_list = []

        for staff in all_staff:

            user = User.query.get(staff.user_id)

            staff_list.append({

                "staff_id": staff.id,
                "staff_name": staff.staff_name,
                "email": user.email,
                "phone_no": staff.phone_no,
                "gender": staff.gender,
                "age": staff.age,
                "address": staff.address,
                "experience": staff.experience,
                "joined_at": staff.joined_at.isoformat() if staff.joined_at else None,
                "is_available": staff.is_available

            })

        return {
            "message": "Staff fetched successfully",
            "staff": staff_list
        }, 200
class AssignStaff(Resource):

    @jwt_required()
    def put(self, trek_id):

        # Check Admin
        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403


        data = request.get_json()

        if not data:
            return {
                "message": "Request body is required"
            }, 400


        staff_id = data.get("staff_id")

        if not staff_id:
            return {
                "message": "Staff ID is required"
            }, 400


        # Check Trek
        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            }, 404


        # Check Staff
        staff = Staff.query.get(staff_id)

        if not staff:
            return {
                "message": "Staff not found"
            }, 404


        # Check Availability
        if not staff.is_available:
            return {
                "message": "Staff is not available"
            }, 400


        try:

            # Assign Staff
            trek.staff_id = staff.id


            # Create Notification
            notification = Notification(

                message=f"You have been assigned to trek: {trek.trek_name}",

                staff_id=staff.id

            )

            db.session.add(notification)


            # Save database changes
            db.session.commit()


            # Send email through Celery

            user = User.query.get(staff.user_id)
            if user:

                send_staff_assignment_email.delay(

                    user.email,

                    staff.staff_name,

                    trek.trek_name,

                    trek.location

            )


            return {

                "message": "Staff assigned successfully"

            }, 200


        except Exception as e:

            db.session.rollback()

            print("Assign Staff Error:", e)

            return {

                "message": "Database Error"

            }, 500
        
class UnassignStaff(Resource):

    @jwt_required()
    def put(self, trek_id):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403


        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            }, 404


        # Get currently assigned staff
        staff_id = trek.staff_id

        if not staff_id:
            return {
                "message": "No staff assigned to this trek"
            }, 400


        staff = Staff.query.get(staff_id)

        if not staff:
            return {
                "message": "Assigned staff not found"
            }, 404


        try:

            # Remove staff from trek
            trek.staff_id = None


            # Create notification
            notification = Notification(

                message=f"You have been unassigned from trek: {trek.trek_name}",

                staff_id=staff.id

            )

            db.session.add(notification)


            # Save changes
            db.session.commit()


            # Send email
            user = User.query.get(staff.user_id)

            if user:

                send_staff_unassignment_email.delay(

                    user.email,

                    staff.staff_name,

                    trek.trek_name,

                    trek.location

                )


            return {
                "message": "Staff removed successfully"
            }, 200


        except Exception as e:

            db.session.rollback()

            print("Unassign Staff Error:", e)

            return {
                "message": "Database Error"
            }, 500
        
class UploadTrekImage(Resource):

    @jwt_required()
    def post(self, trek_id):

        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message":"Access Denied"
            },403


        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message":"Trek not found"
            },404

        if "image" not in request.files:
            return {
                "message":"No image uploaded"
            },400

        image = request.files["image"]

        filename = secure_filename(image.filename)

        try:

            image.save(
                os.path.join(
                    current_app.config["UPLOAD_FOLDER"],
                    filename
                )
            )

            new_image = Trek_Image(

                image_url=f"uploads/{filename}",
                trek_id=trek.id

            )

            db.session.add(new_image)
            db.session.commit()


            return {
                "message":"Image uploaded successfully",
                "image_url":new_image.image_url
            },201

        except Exception:

            db.session.rollback()

        return {
            "message":"Database Error"
        },500
    

class GetTrekImages(Resource):

    def get(self, trek_id):

        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message":"Trek not found"
            },404

        images = Trek_Image.query.filter_by(trek_id=trek_id).all()


        image_list=[]

        for image in images:

            image_list.append({
                "image_id":image.id,
                "image_url":image.image_url

            })


        return{
            "message":"Images fetched successfully",
            "images":image_list
        },200


class DeleteTrekImage(Resource):

    @jwt_required()
    def delete(self,image_id):

        claims=get_jwt()

        if claims["role"]!="admin":

            return{
                "message":"Access Denied"
            },403


        image=Trek_Image.query.get(image_id)

        if not image:

            return{
                "message":"Image not found"
            },404

        try:

            image_path=os.path.join(
                current_app.root_path,
                image.image_url
            )


            if os.path.exists(image_path):
                os.remove(image_path)

            db.session.delete(image)
            db.session.commit()


            return{
                "message":"Image deleted successfully"
            },200

        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500


