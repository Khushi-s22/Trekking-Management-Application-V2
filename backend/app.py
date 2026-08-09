from flask import Flask , jsonify , request , make_response
from models import db ,User ,Admin
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_restful import Api 
from flask_mail import Mail
import os
from flask import send_from_directory 
from routes.auth_routes import Login , Register , LogOut ,GetProfile ,GetNotifications ,MarkNotificationRead
from routes.admin_routes import (AdminDashboard , CreateStaff ,DeleteStaff, GetAllStaff, AssignStaff,
                                GetTrekImages ,UploadTrekImage ,DeleteTrekImage ,UnassignStaff)
from routes.trek_routes import (CreateTrek ,GetAllTreks ,GetSingleTrek , UpdateTrek , DeleteTrek)
from routes.booking_routes import (GetAllBookings , ApproveBooking , RejectBooking , MyBookings ,
                                    CancelBooking)
from routes.payment_routes import (GetAllPayments, PaymentReport ,  MakePayment , PaymentHistory)
from routes.staff_routes import (StaffDashboard , UpdateStaffProfile ,MyTreks , StaffTrekDetails ,
                                UpdateTrekStatus , TrekkerList ,AddTrekHistory, UpdateAvailability ,
                                StaffTrekHistory ,StaffBookings)
from routes.trekker_routes import (TrekkerDashboard , UpdateTrekkerProfile , BookTrek , AddReview ,
                                   TrekHistory )

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "secret123"
app.config["JWT_SECRET_KEY"] = "jwt-secret-key" 
app.config["MAIL_SERVER"] = "localhost"
app.config["MAIL_PORT"] = 1025
app.config["MAIL_USE_TLS"] = False
app.config["MAIL_USE_SSL"] = False
app.config["MAIL_DEFAULT_SENDER"] = "noreply@trekmate.com"
app.config["UPLOAD_FOLDER"] = "uploads"

os.makedirs(
    app.config["UPLOAD_FOLDER"],
    exist_ok=True
)

CORS(
    app,
    resources={
        r"/api/*": {
            "origins": ["http://localhost:5173"]
        }
    },
    supports_credentials=True
)
mail = Mail(app)


#connect SQLAlchemy with Flask
db.init_app(app)

jwt = JWTManager()
jwt.init_app(app)

# Create tables 
with app.app_context():
    db.create_all()


api = Api(app) 

api.add_resource(Login ,"/api/login")
api.add_resource(Register , "/api/register")
api.add_resource(LogOut , "/api/logout")
api.add_resource(GetProfile, "/api/profile")
api.add_resource(GetNotifications,"/api/notifications")
api.add_resource(MarkNotificationRead,"/api/notification/<int:notification_id>/read")


#================ Admin Routes ================================

api.add_resource(AdminDashboard, "/api/admin/dashboard")
api.add_resource(CreateStaff , "/api/admin/create-staff")
api.add_resource(DeleteStaff ,"/api/admin/staff/<int:staff_id>")
api.add_resource(GetAllStaff, "/api/admin/staff")
api.add_resource(CreateTrek, "/api/admin/create-trek")
api.add_resource(AssignStaff , "/api/admin/assign-staff/<int:trek_id>")
api.add_resource(UnassignStaff,"/api/admin/unassign-staff/<int:trek_id>")
api.add_resource(UpdateTrek, "/api/admin/update-trek/<int:trek_id>")
api.add_resource(DeleteTrek, "/api/admin/delete-trek/<int:trek_id>")
api.add_resource(GetAllBookings ,"/api/admin/bookings")
api.add_resource(ApproveBooking , "/api/admin/booking/approve/<int:booking_id>")
api.add_resource(RejectBooking , "/api/admin/booking/reject/<int:booking_id>")
api.add_resource(PaymentReport,"/api/admin/payment-report")
api.add_resource(GetAllPayments,"/api/admin/payments")
api.add_resource(UploadTrekImage,"/api/admin/trek/<int:trek_id>/images")
api.add_resource(DeleteTrekImage,"/api/admin/image/<int:image_id>")

#================== Staff Routes ==============================

api.add_resource(StaffDashboard,"/api/staff/dashboard")
api.add_resource(UpdateStaffProfile,"/api/staff/update-profile")
api.add_resource(MyTreks,"/api/staff/my-treks")
api.add_resource(StaffTrekDetails,"/api/staff/trek/<int:trek_id>")
api.add_resource(UpdateTrekStatus,"/api/staff/trek-status/<int:trek_id>")
api.add_resource(TrekkerList,"/api/staff/trek/<int:trek_id>/trekkers")
api.add_resource(AddTrekHistory,"/api/staff/trek-history")
api.add_resource(UpdateAvailability,"/api/staff/availability")
api.add_resource(StaffTrekHistory,"/api/staff/trek-history")
api.add_resource(StaffBookings,"/api/staff/bookings")

#=============== Trek Routes ======================

api.add_resource(GetAllTreks, "/api/treks")
api.add_resource(GetSingleTrek, "/api/treks/<int:trek_id>")
api.add_resource(GetTrekImages,"/api/trek/<int:trek_id>/images")

#================= Trekker Routes ================

api.add_resource(TrekkerDashboard,"/api/trekker/dashboard")
api.add_resource(UpdateTrekkerProfile,"/api/trekker/update-profile")
api.add_resource(BookTrek,"/api/trekker/book-trek")
api.add_resource(MyBookings,"/api/trekker/bookings")
api.add_resource(CancelBooking,"/api/trekker/cancel-booking/<int:booking_id>")
api.add_resource(MakePayment,"/api/trekker/payment")
api.add_resource(PaymentHistory,"/api/trekker/payment-history")
api.add_resource(AddReview,"/api/trekker/review")
api.add_resource(TrekHistory,"/api/trekker/history")


@app.route("/uploads/<path:filename>")
def uploaded_file(filename):

    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename
    )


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

    return ("Admin created") '''

if __name__ == "__main__":
    app.run(debug = True )



#===================================================================================================


#====================================================================================================
#====================================================================================================

# Public API → @jwt_required() nahi
# Logged-in user ke liye API → @jwt_required()
# Specific role ke liye API → @jwt_required() + role check
'''Important:

Ye basic logout hai. Ismein frontend token ko delete karega:

localStorage.removeItem("access_token")
localStorage.removeItem("role")

Phir user login page par chala jayega.'''

