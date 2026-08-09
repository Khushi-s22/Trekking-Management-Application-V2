from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    admin_profile = db.relationship('Admin', backref='user', uselist=False)
    trekker_profile = db.relationship('Trekker', backref='user', uselist=False)
    staff_profile = db.relationship('Staff', backref='user', uselist=False)

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    treks = db.relationship('Treks' , backref='admin')

class Trekker(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    trekker_name = db.Column(db.String(50), nullable=False) 
    phone_no = db.Column(db.String(15), unique=True, nullable=False)
    gender = db.Column(db.String(10), nullable=True)
    age = db.Column(db.Integer, nullable=True)
    address = db.Column(db.Text)
    medical_issue = db.Column(db.Text)
    emergency_contact = db.Column(db.String(15),nullable=True)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    bookings = db.relationship('Bookings' , backref='trekker')
    notifications = db.relationship('Notification',backref='trekker')
    reviews = db.relationship('Trek_Reviews',backref='trekker')
    trek_history = db.relationship('Trek_History',backref='trekker')
 

class Staff(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    staff_name = db.Column(db.String(50), nullable=False) 
    phone_no = db.Column(db.String(15), unique=True, nullable=False)
    gender = db.Column(db.String(10), nullable=True)
    age = db.Column(db.Integer, nullable=True)
    address = db.Column(db.Text)
    experience = db.Column(db.String(100))
    joined_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_available = db.Column(db.Boolean,default=True)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    treks = db.relationship('Treks' , backref='staff')
    history = db.relationship('Trek_History',backref='staff')
    notifications = db.relationship('Notification',backref='staff')


class Treks(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    trek_name = db.Column(db.String(150), nullable = False)
    location = db.Column(db.String(150), nullable = False)
    difficulty = db.Column(db.String(150), nullable = False)
    duration = db.Column(db.String(50), nullable = False)
    available_slots = db.Column(db.Integer, nullable = False)
    price = db.Column(db.Integer, nullable = False)
    trek_description = db.Column(db.Text)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    status = db.Column(db.String(50), nullable = False) # open/closed 
    trek_status = db.Column(db.String(50),nullable=False ,default= 'upcoming')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    admin_id = db.Column(db.Integer, db.ForeignKey('admin.id'), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)
    bookings = db.relationship('Bookings' , backref='trek')
    images = db.relationship('Trek_Image',backref='trek')
    reviews = db.relationship('Trek_Reviews', backref='trek')
    history = db.relationship('Trek_History',backref='trek')

class Bookings(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    total_people = db.Column(db.Integer, nullable = False)
    booking_date = db.Column(db.DateTime, default=datetime.utcnow)
    booking_status = db.Column(db.String(50), nullable=False,default = "pending") #confirmed/cancelled/pending
    booking_payment_status = db.Column(db.String(50), nullable = False) # paid/unpaid/refunded

    trekker_id = db.Column(db.Integer, db.ForeignKey('trekker.id'), nullable=False)
    trek_id = db.Column(db.Integer, db.ForeignKey('treks.id'), nullable=False)
    payment = db.relationship('Payments', backref='booking', uselist=False)
    
class Payments(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    amount = db.Column(db.Float, nullable = False)
    payment_method = db.Column(db.String(50), nullable = False)
    payment_status = db.Column(db.String(50), nullable = False) #paid / failed / pending
    paid_at =  db.Column(db.DateTime, default=datetime.utcnow)

    booking_id = db.Column(db.Integer, db.ForeignKey('bookings.id'), nullable=False)

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    message = db.Column(db.Text , nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime,default=datetime.utcnow)


    trekker_id = db.Column(db.Integer,db.ForeignKey('trekker.id'),nullable=True)
    staff_id = db.Column(db.Integer,db.ForeignKey('staff.id'),nullable=True)

class Trek_Image(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    image_url = db.Column(db.String(500))
    uploaded_at =  db.Column(db.DateTime, default=datetime.utcnow)

    trek_id = db.Column(db.Integer,db.ForeignKey('treks.id'))

class Trek_Reviews(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    rating = db.Column(db.Integer)# out of 10 
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    trekker_id = db.Column(db.Integer,db.ForeignKey('trekker.id'))
    trek_id = db.Column(db.Integer,db.ForeignKey('treks.id'))

class Trek_History(db.Model): # user's trek history 
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    completed_on =  db.Column(db.Date)
    feedback = db.Column(db.Text)

    trekker_id = db.Column(db.Integer,db.ForeignKey('trekker.id'))
    trek_id = db.Column(db.Integer,db.ForeignKey('treks.id'))
    staff_id = db.Column(db.Integer,db.ForeignKey('staff.id'))



    



