import { defineStore } from "pinia"
import { apiRequest } from "@/services/api";

export const useTrekkerStore = defineStore("trekker", {

    state: () => ({

        dashboard: {},

        totalBookings: 0,
        upcomingTreks: 0,
        completedTreks: 0,
        pendingBookings: 0,
        totalPayments: 0,
        unreadNotifications: 0,

        // Upcoming booked trek
        upcomingBooking: null,

        // All available treks
        treks: [],

        // Upcoming available treks
        upcomingTrekList: [],

        bookings: [],
        notifications: [],
        history: [],
        profile: null,
        paymentHistory: [],
        loading: false,
        error: ""

    }),


    actions: {

        // ================= DASHBOARD =================

        async fetchTrekkerDashboard() {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    "/api/trekker/dashboard",
                    "GET"
                )

                console.log(
                    "Trekker Dashboard Response:",
                    response
                )

                this.dashboard = response.dashboard || {}

                const data = response.dashboard || response

                this.totalBookings =
                    data.total_bookings || 0

                this.upcomingTreks =
                    data.upcoming_treks || 0

                this.completedTreks =
                    data.completed_treks || 0

                this.pendingBookings =
                    data.pending_bookings || 0

                this.totalPayments =
                    data.total_payments || 0

                this.unreadNotifications =
                    data.unread_notifications || 0

                this.upcomingBooking =
                    data.upcoming_booking || null

                return response

            } catch (error) {

                console.error(
                    "Trekker Dashboard Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Failed to load dashboard"

                throw error

            } finally {

                this.loading = false

            }

        }, 
        // ================= GET ALL TREKS =================

        async fetchTreks() {

            try {

                this.loading = true
                    this.error = ""

                const response = await apiRequest(
                    "/api/treks",
                    "GET",
                    null,
                    false
                )

                console.log("Treks Response:", response)

                this.treks = response.treks || []

                // ================= UPCOMING TREKS =================

                const today = new Date()

                this.upcomingTrekList = this.treks.filter(trek => {

                    if (!trek.start_date) {
                        return false
                    }

                const startDate = new Date(trek.start_date)

                return startDate >= today

            })

                this.upcomingTreks =
                    this.upcomingTrekList.length

                console.log(
                    "Upcoming Treks:",
                    this.upcomingTreks
                )

                console.log(
                    "Upcoming Trek List:",
                    this.upcomingTrekList
                )

                return response

            } catch (error) {

                console.error(
                    "Treks Error:",
                    error
                )

                this.error =
                error.message || "Failed to fetch treks"

            throw error

            } finally {

                this.loading = false

            }

        },

        async fetchMyBookings() {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    "/api/trekker/bookings",
                    "GET",
                    null,
                    true
                )

                console.log(
                    "My Bookings Response:",
                    response
                )

                this.bookings =
                    response.bookings || []

                return response

            } catch (error) {

                console.error(
                    "My Bookings Error:",
                    error
                )

                this.error =
                error.message ||
                "Failed to fetch bookings"

            throw error

            } finally {

                this.loading = false

            }

        },
        async cancelBooking(bookingId) {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    `/api/trekker/cancel-booking/${bookingId}`,
                    "DELETE",
                    null,
                    true
                )

                console.log(
                    "Cancel Booking Response:",
                    response
                )

                return response

            } catch (error) {

                console.error(
                    "Cancel Booking Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Failed to cancel booking"

            throw error

            } finally {

                this.loading = false

            }

        },

        async makePayment(bookingId, paymentMethod) {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    "/api/trekker/payment",
                    "POST",
                {
                    booking_id: bookingId,
                    payment_method: paymentMethod
                },
                    true
                )

                console.log(
                    "Payment Response:",
                    response
                )

                return response

            } catch (error) {

                console.error(
                    "Make Payment Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Payment failed"

            throw error

            } finally {

                this.loading = false

            }

        },

        async fetchPaymentHistory() {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    "/api/trekker/payment-history",
                    "GET",
                    null,
                    true
                )

                console.log(
                    "Payment History Response:",
                    response
                )

                this.paymentHistory =
                    response.payments || []

                return response

            } catch (error) {

                console.error(
                    "Payment History Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Failed to fetch payment history"

            throw error

            } finally {

                this.loading = false

            }

        },

        async fetchTrekImages(trekId) {

            try {

                const response = await apiRequest(
                    `/api/trek/${trekId}/images`,
                    "GET",
                    null,
                    false
                )

                console.log(
                    `Images for trek ${trekId}:`,
                    response
                )

                return response.images || []

            } catch (error) {

                console.error(
                    "Trek Images Error:",
                    error
                )

                return []

            }

        },

        // ================= FETCH PROFILE =================

        async fetchProfile() {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    "/api/profile",
                    "GET",
                    null,
                    true
                )

                console.log(
                    "Profile Response:",
                    response
                )

                this.profile =
                    response.profile || null

                return response

            } catch (error) {

                console.error(
                    "Profile Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Failed to fetch profile"

            throw error

            } finally {

                this.loading = false

            }

        },


        // ================= UPDATE PROFILE =================

        async updateProfile(profileData) {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    "/api/trekker/update-profile",
                    "PUT",
                    profileData,
                    true
                )

                console.log(
                    "Update Profile Response:",
                    response
                )

                // Refresh profile after update
                await this.fetchProfile()

                return response

            } catch (error) {

                console.error(
                    "Update Profile Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Failed to update profile"

            throw error

            } finally {

                this.loading = false

            }

        },

        // ================= FETCH NOTIFICATIONS =================

        async fetchNotifications() {

            try {

                this.loading = true
                this.error = ""

                const response = await apiRequest(
                    "/api/notifications",
                    "GET",
                    null,
                    true
                )

                console.log(
                    "Trekker Notifications:",
                    response
                )

                this.notifications =
                    response.notifications || []

                return response

            } catch (error) {

                console.error(
                    "Fetch Notifications Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Failed to load notifications"

            throw error

            } finally {

                this.loading = false

            }

        },


        // ================= MARK NOTIFICATION READ =================

        async markNotificationRead(notificationId) {

            try {

                this.error = ""

                const response = await apiRequest(

                    `/api/notification/${notificationId}/read`,

                    "PUT",

                    null,

                    true

                )

                console.log(
                    "Mark Notification Read:",
                        response
                )


                // Update notification in store

                const notification =
                    this.notifications.find(
                        item =>
                            item.notification_id === notificationId
                    )


                if (notification) {

                    notification.is_read = true

                }


                return response

            } catch (error) {

                console.error(
                    "Mark Notification Read Error:",
                    error
                )

                this.error =
                    error.message ||
                    "Failed to mark notification as read"

            throw error

            }

        },

    }

})