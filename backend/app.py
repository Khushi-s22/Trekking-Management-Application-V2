from flask import Flask , jsonify , request
from models import db
from models import User, Admin, Trekker, Staff, Treks, Notification, Bookings , Payments, Trek_Image, Trek_Reviews , Trek_History
from config import Config
from werkzeug.security import check_password_hash, generate_password_hash 
from flask_jwt_extended import JWTManager
from flask_cors import CORS




app = Flask(__name__)
app.config.from_object(Config)

CORS(app)  

#connect SQLAlchemy with Flask
db.init_app(app)

jwt = JWTManager()
jwt.init_app(app)

# Create tables 
with app.app_context():
    db.create_all()

#===================================================================================================

'''@app.route('/create_admin')
def create_admin():
    if User.query.filter_by(role='admin').first():
        return "Admin already exists"

    user = User(
        email="admin01@gmail.com",
        password=generate_password_hash("admin234"),
        role="admin"
    )
    db.session.add(user)
    db.session.commit()

    admin = Admin(name="Admin", user_id=user.id)
    db.session.add(admin)
    db.session.commit()

    return ("Admin created")  '''

#====================================================================================================
#====================================================================================================

@app.route("/")
def home():
    return "Trekking Management Application "


if __name__ == "__main__":
    app.run(debug = True )
