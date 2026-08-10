from flask_restful import Resource
from flask import request
from datetime import datetime
from models import db, Treks,Admin
from flask_jwt_extended import ( get_jwt_identity, jwt_required, get_jwt)

class CreateTrek(Resource):

    @jwt_required()
    def post(self):

        # Check Admin
        claims = get_jwt()

        if claims["role"] != "admin":
            return {
                "message": "Access Denied"
            }, 403

        data = request.get_json()

        trek_name = data.get("trek_name")
        location = data.get("location")
        difficulty = data.get("difficulty")
        duration = data.get("duration")
        available_slots = data.get("available_slots")
        price = data.get("price")
        trek_description = data.get("trek_description")
        start_date = data.get("start_date")
        end_date = data.get("end_date")

        # Required Fields
        if not all([
            trek_name,
            location,
            difficulty,
            duration,
            available_slots,
            price,
            start_date,
            end_date
        ]):
            return {
                "message": "All required fields are mandatory"
            }, 400

        # Get Logged-in Admin
        user_id = int(get_jwt_identity())

        admin = Admin.query.filter_by(user_id=user_id).first()

        if not admin:
            return {
                "message": "Admin not found"
            }, 404

        try:

            new_trek = Treks(
                trek_name=trek_name,
                location=location,
                difficulty=difficulty,
                duration=duration,
                available_slots=available_slots,
                price=price,
                trek_description=trek_description,
                start_date=datetime.strptime(start_date, "%Y-%m-%d").date(),
                end_date=datetime.strptime(end_date, "%Y-%m-%d").date(),
                status="open",
                trek_status="upcoming",
                admin_id=admin.id
            )

            db.session.add(new_trek)
            db.session.commit()

            return {
            "message": "Trek created successfully",
            "trek_id": new_trek.id
            }, 201
        
        except Exception:

            db.session.rollback()

            return {
                "message": "Database Error"
            },500
    

class GetAllTreks(Resource):

    def get(self):

        treks = Treks.query.all()

        trek_list = []

        for trek in treks:

            trek_list.append({
                "trek_id": trek.id,
                "trek_name": trek.trek_name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "available_slots": trek.available_slots,
                "price": trek.price,
                "description": trek.trek_description,
                "start_date": trek.start_date.isoformat() if trek.start_date else None,
                "end_date": trek.end_date.isoformat() if trek.end_date else None,
                "status": trek.status,
                "trek_status": trek.trek_status,
                "staff_id": trek.staff_id
            })

        return {
            "message": "Treks fetched successfully",
            "treks": trek_list
        }, 200

class GetSingleTrek(Resource):

    def get(self, trek_id):

        trek = Treks.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            }, 404


        return {
            "message": "Trek fetched successfully",
            "trek": {
                "trek_id": trek.id,
                "trek_name": trek.trek_name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "available_slots": trek.available_slots,
                "price": trek.price,
                "description": trek.trek_description,
                "start_date":  trek.start_date.isoformat() if trek.start_date else None,
                "end_date":  trek.end_date.isoformat() if trek.end_date else None,
                "status": trek.status,
                "trek_status": trek.trek_status,
                "staff_id": trek.staff_id
            }
        }, 200



class UpdateTrek(Resource):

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


        data = request.get_json()

        

        trek.trek_name = data.get("trek_name", trek.trek_name)
        trek.location = data.get("location", trek.location)
        trek.difficulty = data.get("difficulty", trek.difficulty)
        trek.duration = data.get("duration", trek.duration)
        trek.available_slots = data.get("available_slots", trek.available_slots)
        trek.price = data.get("price", trek.price)
        trek.trek_description = data.get("trek_description", trek.trek_description)
        trek.status = data.get("status", trek.status)
        trek.trek_status = data.get("trek_status", trek.trek_status)

        try :

            db.session.commit()


            return {
                "message": "Trek updated successfully"
            }, 200
        except Exception:

            db.session.rollback()

            return {
                "message": "Database Error"
            },500

class DeleteTrek(Resource):

    @jwt_required()
    def delete(self, trek_id):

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

        try:

            db.session.delete(trek)
            db.session.commit()

            return {
                "message": "Trek deleted successfully"
            }, 200

        except Exception:

            db.session.rollback()

            return {
                "message": "Database Error"
            },500