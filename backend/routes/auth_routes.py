from flask_restful import Resource
from flask import request 
from models import db, User , Trekker ,Admin ,Notification ,Staff
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import (create_access_token, jwt_required, get_jwt ,get_jwt_identity)

class Login(Resource):
    def post(self):
        data = request.get_json()

        email = data.get('email')
        password = data.get('password')

        if not email or not password :
            return {
                "message" : "Email and Password are required"
            },400

        user = User.query.filter_by(email = email).first()

        if not user :
            return {
                "message": "Invalid Email or Password"
            },400

        correct_password = check_password_hash(user.password, password)

        if not correct_password:
            return {
                "message" : "Invalid Email or Password"
            },400

        access_token = create_access_token(
            identity = str(user.id),
            additional_claims ={
                "role": user.role
            }
        )

        return{
            "message": "Login successful",
            "access_token" : access_token,
            "role" : user.role,
            "user_id":user.id
        }, 200


class Register(Resource):
    def post(self):

        data = request.get_json()

        email = data.get("email")
        password = data.get("password")
        trekker_name = data.get("trekker_name")
        phone_no = data.get("phone_no")

        # Required fields
        if not email or not password or not trekker_name or not phone_no:
            return {
                "message": "All fields are required"
            }, 400

        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return {
                "message": "User already exists"
            }, 400

        # Hash password
        hashed_password = generate_password_hash(password)

        try:

        # Create User
            new_user = User(
                email=email,
                password=hashed_password,
                role="trekker"
            )

            db.session.add(new_user)
            db.session.flush()

            # Create Trekker Profile
            new_trekker = Trekker(
                trekker_name=trekker_name,
                phone_no=phone_no,
                user_id=new_user.id
            )

            db.session.add(new_trekker)
            db.session.commit()

            return {
                "message": "Trekker Registered Successfully",
                "user_id": new_user.id
            }, 201
        except Exception:

            db.session.rollback()

        return {
            "message": "Database Error"
        },500

    
class LogOut(Resource):
    @jwt_required()
    def post(self):
        return{
            "message" : "Logout Successfully"
        } , 200


class GetProfile(Resource):

    @jwt_required()
    def get(self):

        user_id = int(get_jwt_identity())

        
        claims = get_jwt()


        role = claims["role"]

        user = User.query.get(user_id)

        if not user:
            return {
                "message": "User not found"
            },404


        # ================= Admin =================

        if role == "admin":

            admin = Admin.query.filter_by(
                user_id=user_id
            ).first()

            if not admin:
                return {
                    "message": "Admin profile not found"
                },404

            return {
                "message": "Profile fetched successfully",

                "profile": {

                    "id": admin.id,

                    "name": admin.name,

                    "email": user.email,

                    "role": user.role,

                    "created_at": user.created_at.strftime("%d-%m-%Y %H:%M:%S")

                }

            },200


        # ================= Staff =================

        elif role == "staff":

            staff = Staff.query.filter_by(
                user_id=user_id
            ).first()

            if not staff:
                return {
                    "message": "Staff profile not found"
                },404

            return {

                "message": "Profile fetched successfully",

                "profile": {

                    "id": staff.id,

                    "name": staff.staff_name,

                    "email": user.email,

                    "phone_no": staff.phone_no,

                    "gender": staff.gender,

                    "age": staff.age,

                    "address": staff.address,

                    "experience": staff.experience,

                    "joined_at": staff.joined_at.strftime("%d-%m-%Y"),

                    "is_available": staff.is_available,

                    "role": user.role,

                    "created_at": user.created_at.strftime("%d-%m-%Y %H:%M:%S")

                }

            },200


        # ================= Trekker =================

        elif role == "trekker":

            trekker = Trekker.query.filter_by(
                user_id=user_id
            ).first()

            if not trekker:
                return {
                    "message": "Trekker profile not found"
                },404

            return {

                "message": "Profile fetched successfully",

                "profile": {

                    "id": trekker.id,

                    "name": trekker.trekker_name,

                    "email": user.email,

                    "phone_no": trekker.phone_no,

                    "gender": trekker.gender,

                    "age": trekker.age,

                    "address": trekker.address,

                    "medical_issue": trekker.medical_issue,

                    "emergency_contact": trekker.emergency_contact,

                    "role": user.role,

                    "created_at": user.created_at.strftime("%d-%m-%Y %H:%M:%S")

                }

            },200


        return {

            "message": "Invalid role"

        },400


class GetNotifications(Resource):

    @jwt_required()
    def get(self):

        user_id = int(get_jwt_identity())

        claims = get_jwt()

        role = claims["role"]

        # ================= Admin =================

        if role == "admin":

            return {
                "message": "Admin has no notifications",
                "notifications": []
            },200


        # ================= Staff =================

        elif role == "staff":

            staff = Staff.query.filter_by(
                user_id=user_id
            ).first()

            if not staff:
                return {
                    "message": "Staff profile not found"
                },404

            notifications = Notification.query.filter_by(
                staff_id=staff.id
            ).order_by(
                Notification.created_at.desc()
            ).all()


        # ================= Trekker =================

        elif role == "trekker":

            trekker = Trekker.query.filter_by(
                user_id=user_id
            ).first()

            if not trekker:
                return {
                    "message": "Trekker profile not found"
                },404

            notifications = Notification.query.filter_by(
                trekker_id=trekker.id
            ).order_by(
                Notification.created_at.desc()
            ).all()

        else:

            return {
                "message": "Invalid role"
            },400


        notification_list = []

        for notification in notifications:

            notification_list.append({

                "notification_id": notification.id,

                "message": notification.message,

                "is_read": notification.is_read,

                "created_at": notification.created_at.strftime("%d-%m-%Y %H:%M:%S")

            })


        return {

            "message": "Notifications fetched successfully",

            "total_notifications": len(notification_list),

            "unread_notifications": len(
                [n for n in notification_list if not n["is_read"]]
            ),

            "notifications": notification_list

        },200   



class MarkNotificationRead(Resource):

    @jwt_required()
    def put(self, notification_id):

        user_id = int(get_jwt_identity())

        claims = get_jwt()

        role = claims["role"]


        notification = Notification.query.get(notification_id)

        if not notification:
            return {
                "message": "Notification not found"
            },404


        # ================= Admin =================

        if role == "admin":

            return {
                "message": "Admin has no notifications"
            },403


        # ================= Staff =================

        elif role == "staff":

            staff = Staff.query.filter_by(
                user_id=user_id
            ).first()

            if not staff:
                return {
                    "message": "Staff profile not found"
                },404

            if notification.staff_id != staff.id:
                return {
                    "message": "Access Denied"
                },403


        # ================= Trekker =================

        elif role == "trekker":

            trekker = Trekker.query.filter_by(
                user_id=user_id
            ).first()

            if not trekker:
                return {
                    "message": "Trekker profile not found"
                },404

            if notification.trekker_id != trekker.id:
                return {
                    "message": "Access Denied"
                },403


        else:

            return {
                "message": "Invalid role"
            },400


        notification.is_read = True

        try:

            db.session.commit()

            return {

                "message": "Notification marked as read"

            },200

        except Exception:

            db.session.rollback()

            return {

                "message": "Database Error"

            },500