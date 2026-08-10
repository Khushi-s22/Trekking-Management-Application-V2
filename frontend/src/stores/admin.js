import { defineStore } from "pinia";
import { apiRequest } from "@/services/api";

export const useAdminStore = defineStore("admin", {

    state: () => ({

        dashboard: {},
        staff: [],
        treks: [],
        bookings: [],
        payments: [],
        paymentReport: {},
        loading: false,
        error: ""

    }),

    getters: {

        totalUsers: (state) => state.dashboard.total_users || 0,

        totalTrekkers: (state) => state.dashboard.total_trekkers || 0,

        totalStaff: (state) => state.dashboard.total_staff || 0,

        totalTreks: (state) => state.dashboard.total_treks || 0,

        upcomingTreks: (state) => state.dashboard.upcoming_treks || 0,

        ongoingTreks: (state) => state.dashboard.ongoing_treks || 0,

        completedTreks: (state) => state.dashboard.completed_treks || 0,

        totalBookings: (state) => state.dashboard.total_bookings || 0,

        pendingBookings: (state) => state.dashboard.pending_bookings || 0,

        confirmedBookings: (state) => state.dashboard.confirmed_bookings || 0,

        cancelledBookings: (state) => state.dashboard.cancelled_bookings || 0,

        successfulPayments: (state) => state.dashboard.successful_payments || 0,

        pendingPayments: (state) => state.dashboard.pending_payments || 0,

        failedPayments: (state) => state.dashboard.failed_payments || 0,

        totalRevenue: (state) => state.dashboard.total_revenue || 0,

        totalPayments: (state) =>
            state.paymentReport.total_payments || 0,

        successfulPayments: (state) =>
            state.paymentReport.successful_payments || 0,

        failedPayments: (state) =>
            state.paymentReport.failed_payments || 0,

        pendingPayments: (state) =>
            state.paymentReport.pending_payments || 0,

        totalRevenue: (state) =>
            state.paymentReport.total_revenue || 0,

    },

    actions: {

        async fetchDashboard() {

            this.loading = true;

            this.error = "";

            try {

                const data = await apiRequest(
                    "/api/admin/dashboard"
                );

                this.dashboard = data.data;

            }

            catch (error) {

                this.error = error.message;

            }

            finally {

                this.loading = false;

            }

        },

       async fetchStaff() {

            try {

                const data = await apiRequest(
                "/api/admin/staff"
                );

                console.log("Staff API Response:", data);

                this.staff = data.staff || [];

            } catch (error) {

                console.error("Staff API Error:", error);

                this.error = error.message;

                this.staff = [];

            }

        },

        async createStaff(staffData) {

            try {

                const data = await apiRequest(
                    "/api/admin/create-staff",
                    "POST",
                    staffData
                );

                // Staff list refresh
                await this.fetchStaff();

                return data;

            } catch (error) {

                this.error = error.message;

            throw error;

            }

        },      

        async deleteStaff(staffId) {

            try {

                const data = await apiRequest(
                    `/api/admin/staff/${staffId}`,
                    "DELETE"
                );

                // Staff list refresh
                await this.fetchStaff();

                    return data;

            } catch (error) {

                this.error = error.message;

            throw error;

            }

        }, 

        async fetchTreks() {

            try {

                const data = await apiRequest(
                    "/api/treks"
                );

                console.log("Treks API Response:", data);

                this.treks = data.treks || [];

            } catch (error) {

                console.error("Treks API Error:", error);

                this.error = error.message;

                this.treks = [];

            }

        },

        async createTrek(trekData) {

            try {

                const data = await apiRequest(
                    "/api/admin/create-trek",
                    "POST",
                    trekData
                );

                // Trek list refresh
                await this.fetchTreks();

                    return data;

                } catch (error) {

                    this.error = error.message;

                throw error;

            }

        },

        async deleteTrek(trekId) {

            try {

                const data = await apiRequest(
                    `/api/admin/delete-trek/${trekId}`,
                    "DELETE"
                );

                await this.fetchTreks();

                return data;

            } catch (error) {

                this.error = error.message;

            throw error;
            }
        },

        async updateTrek(trekId, trekData) {

            try {

                const data = await apiRequest(
                    `/api/admin/update-trek/${trekId}`,
                    "PUT",
                    trekData
                );

                await this.fetchTreks();

                return data;

            } catch (error) {

                this.error = error.message;

            throw error;
            }
        },

        async assignStaff(trekId, staffId) {

            try {

                const data = await apiRequest(
                    `/api/admin/assign-staff/${trekId}`,
                    "PUT",
                    {
                        staff_id: staffId
                    }
                );

                // Treks list refresh
                await this.fetchTreks();

                    return data;

                } catch (error) {

                    this.error = error.message;

                throw error;

            }

        },
        async unassignStaff(trekId) {

            try {

                const data = await apiRequest(
                    `/api/admin/unassign-staff/${trekId}`,
                    "PUT"
                );

                await this.fetchTreks();

                    return data;

            } catch (error) {

                this.error = error.message;

            throw error;
            }
        },

        async fetchBookings() {

            try {

                const data = await apiRequest(
                    "/api/admin/bookings"
                );

                console.log("Bookings API Response:", data);

                this.bookings = data.bookings || [];

            } catch (error) {

                console.error("Bookings API Error:", error);

                this.error = error.message;

                this.bookings = [];

            throw error;
            }

        },

        async approveBooking(bookingId) {

            try {

                const data = await apiRequest(
                    `/api/admin/booking/approve/${bookingId}`,
                    "PUT"
                );

                await this.fetchBookings();

                    return data;

            } catch (error) {

                this.error = error.message;

            throw error;
            }

        },

        async rejectBooking(bookingId) {

            try {

                const data = await apiRequest(
                    `/api/admin/booking/reject/${bookingId}`,
                    "PUT"
                );

                await this.fetchBookings();

                    return data;

            } catch (error) {

                this.error = error.message;

            throw error;
            }

        },

        async fetchPayments() {

            try {

                const data = await apiRequest(
                    "/api/admin/payments"
                );

                console.log(
                    "Payments API Response:",
                    data
                );

                this.payments = data.payments || [];

            } catch (error) {

                console.error(
                    "Payments API Error:",
                        error
                );

                this.error = error.message;

                this.payments = [];

            }

        },

        async fetchPaymentReport() {

            try {

                const data = await apiRequest(
                    "/api/admin/payment-report"
                );

                console.log(
                    "Payment Report Response:",
                data
                );

                this.paymentReport =
                    data.report || {};

            } catch (error) {

                console.error(
                    "Payment Report Error:",
                    error
                );

                this.error = error.message;

                this.paymentReport = {};

            }

        },
    }

});