import { createRouter, createWebHistory } from "vue-router";

import HomePage from "@/views/auth/HomePage.vue";
import Login from "@/views/auth/LoginView.vue";
import RegisterView from "@/views/auth/RegisterView.vue";
import MyTreks from "@/views/staff/MyTreks.vue";
import AdminDashboard from "@/views/admin/AdminDashboard.vue";
import StaffManagement from "@/views/admin/StaffManagement.vue";
import TrekManagement from "@/views/admin/TrekManagement.vue";
import BookingManagement from "@/views/admin/BookingManagement.vue";
import PaymentManagement from "@/views/admin/PaymentManagement.vue";
import AdminProfile from "@/views/admin/AdminProfile.vue";
import TrekImages from "@/views/admin/TrekImages.vue";
import StaffDashboard from "@/views/staff/StaffDashboard.vue";
import TrekkerDashboard from "@/views/trekker/TrekkerDashboard.vue";
import Notifications from "@/views/staff/Notifications.vue"
import StaffBooking from "@/views/staff/StaffBooking.vue"
import StaffTrekkers from "@/views/staff/StaffTrekkers.vue"
import StaffProfile from "@/views/staff/StaffProfile.vue"
import StaffTrekHistory from "@/views/staff/StaffTrekHistory.vue"
import BookTrek from "@/views/trekker/BookTreK.vue";
import MyBookings from "@/views/trekker/MyBookings.vue"
import Payment from "@/views/trekker/Payment.vue"
import PaymentHistory from "@/views/trekker/PaymentHistory.vue"
import TrekkerProfile from "@/views/trekker/TrekkerProfile.vue"
import TrekkerTreks from "@/views/trekker/TrekkerTreks.vue"
import TrekkerNotifications from "@/views/trekker/TrekkerNotifications.vue"
import TrekkerReview from "@/views/trekker/TrekkerReview.vue"
import TrekkerHistory from "@/views/trekker/TrekkerHistory.vue"

const routes = [

    // ================= HOME =================

    {
        path: "/",
        name: "Home",
        component: HomePage
    },


    // ================= AUTH =================

    {
        path: "/login",
        name: "Login",
        component: Login
    },

    {
        path: "/register",
        name: "Register",
        component: RegisterView
    },


    

    // ================= ADMIN =================

    {
        path: "/admin/dashboard",
        name: "AdminDashboard",
        component: AdminDashboard,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },

    {
        path: "/admin/staff",
        name: "StaffManagement",
        component: StaffManagement,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },

    {
        path: "/admin/treks",
        name: "TrekManagement",
        component: TrekManagement,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },

    {
        path: "/admin/bookings",
        name: "BookingManagement",
        component: BookingManagement,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },

    {
        path: "/admin/payments",
        name: "PaymentManagement",
        component: PaymentManagement,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },

    {
        path: "/admin/profile",
        name: "AdminProfile",
        component: AdminProfile,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },

    {
        path: "/admin/trek-images",
        name: "TrekImages",
        component: TrekImages,

        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },
    

    // ================= STAFF =================

    {
        path: "/staff/dashboard",
        name: "StaffDashboard",
        component: StaffDashboard,

        meta: {
            requiresAuth: true,
            role: "staff"
        }
    },

    {
        path: "/staff/my-treks",
        name: "MyTreks",
        component: MyTreks,

        meta: {
            requiresAuth: true,
            role: "staff"
        }
    },

    {
        path: "/staff/trek/:trek_id",
        name: "StaffTrekDetails",
        component: () => import("@/views/staff/StaffTrekDetails.vue")
    },

    {
        path: "/staff/notifications",
        name: "StaffNotifications",
        component: Notifications
    },

    {
        path: "/staff/bookings",
        name: "StaffBookings",
        component: StaffBooking
    },

    {
        path: "/staff/trekkers",
        name: "StaffTrekkers",
        component: StaffTrekkers,

        meta: {
            requiresAuth: true,
            role: "staff"
        }
    },

    {
        path: "/staff/profile",
        name: "StaffProfile",
        component: StaffProfile,
        meta: {
            requiresAuth: true,
            role: "staff"
        }
    },

    {
        path: "/staff/history",
        name: "StaffTrekHistory",
        component: StaffTrekHistory,

        meta: {
            requiresAuth: true,
            role: "staff"
        }
    },


    // ================= TREKKER =================

    {
        path: "/trekker/dashboard",
        name: "TrekkerDashboard",
        component: TrekkerDashboard,

        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },

    {
        path: "/treks/:trek_id",
        name: "TrekDetails",
        component: () => import("@/views/trekker/TrekDetails.vue"),
        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },
    {
        path: "/trekker/book-trek",
        name: "BookTrek",
        component: BookTrek,

        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },

    {
        path: "/trekker/bookings",
        name: "MyBookings",
        component: MyBookings,

        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },
    {
        path: "/trekker/payment",
        name: "Payment",
        component: Payment,

     meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },

    {
        path: "/trekker/payment-history",
        name: "PaymentHistory",
        component: PaymentHistory,

        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },

    {
        path: "/trekker/treks",
        name: "TrekkerTreks",
        component: TrekkerTreks
    },
    {
        path: "/trekker/profile",
        name: "TrekkerProfile",
        component: TrekkerProfile,
        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },

    {
        path: "/trekker/notifications",
        name: "TrekkerNotifications",
        component: TrekkerNotifications,
        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },

    {
        path: "/trekker/review",
        name: "TrekkerReview",
        component: TrekkerReview
    },

    {
        path: "/trekker/history",
        component: TrekkerHistory,
        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    }

];


const router = createRouter({

    history: createWebHistory(
        import.meta.env.BASE_URL
    ),

    routes

});


// ================= ROUTE GUARD =================

router.beforeEach((to, from, next) => {

    const token = localStorage.getItem("token");

    const role = localStorage.getItem("role");


    // Login required

    if (to.meta.requiresAuth && !token) {

        return next("/login");

    }


    // Already logged in

    if (to.path === "/login" && token) {

        if (role === "admin") {
            return next("/admin/dashboard");
        }

        if (role === "staff") {
            return next("/staff/dashboard");
        }

        if (role === "trekker") {
            return next("/trekker/dashboard");
        }

    }


    // Role check

    if (to.meta.role && role !== to.meta.role) {

        if (role === "admin") {
            return next("/admin/dashboard");
        }

        if (role === "staff") {
            return next("/staff/dashboard");
        }

        if (role === "trekker") {
            return next("/trekker/dashboard");
        }

        return next("/login");

    }


    next();

});


export default router;