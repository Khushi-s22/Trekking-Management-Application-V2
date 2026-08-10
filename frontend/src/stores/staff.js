import { defineStore } from "pinia";
import { apiRequest } from "@/services/api";

export const useStaffStore = defineStore("staff", {

    state: () => ({

        dashboard: {},
        treks: [],
        trekDetails: null,
        history: [],
        trekkers: [],
        notifications: [],
        bookings: [],
        profile: null,
        loading: false,
        error: ""

    }),


    getters: {

        assignedTreks: (state) =>
            state.dashboard.assigned_treks || 0,

        upcomingTreks: (state) =>
            state.dashboard.upcoming_treks || 0,

        ongoingTreks: (state) =>
            state.dashboard.ongoing_treks || 0,

        completedTreks: (state) =>
            state.dashboard.completed_treks || 0,

        totalTrekkers: (state) =>
            state.dashboard.total_trekkers || 0,

        unreadNotifications: (state) =>
            state.dashboard.unread_notifications || 0

    },


    actions: {

        async fetchDashboard() {

            this.loading = true;
            this.error = "";

            try {

                const data = await apiRequest(
                    "/api/staff/dashboard"
                );

                console.log(
                    "Staff Dashboard Response:",
                    data
                );

                this.dashboard =
                    data.dashboard || {};

            } catch (error) {

                console.error(
                    "Staff Dashboard Error:",
                    error
                );

                this.error =
                    error.message;

            } finally {

                this.loading = false;

            }

        } ,
        async fetchMyTreks() {

            this.loading = true;
            this.error = "";

            try {

                const data = await apiRequest(
                    "/api/staff/my-treks"
                );

                console.log(
                    "My Treks Response:",
                    data
                );

                this.treks = data.treks || [];

            } catch (error) {

                console.error(
                    "My Treks Error:",
                    error
                );

                this.error = error.message;

                this.treks = [];

            } finally {

                this.loading = false;

            }

        },

        async fetchTrekDetails(trekId) {

            this.loading = true;
            this.error = "";

            try {

                const data = await apiRequest(
                    `/api/staff/trek/${trekId}`
                );

                console.log(
                    "Trek Details Response:",
                    data
                );

                this.trekDetails =
                    data.trek || null;

            } catch (error) {

                console.error(
                    "Trek Details Error:",
                    error
                );

                this.error =
                    error.message;

                this.trekDetails = null;

            } finally {

                this.loading = false;

            }

        },


        async updateTrekStatus(trekId, trekStatus) {

            this.loading = true;
            this.error = "";

            try {

                const data = await apiRequest(

                    `/api/staff/trek-status/${trekId}`,

                    "PUT",

                    {
                        trek_status: trekStatus
                    }

                );

                console.log(
                    "Status Update Response:",
                    data
                );


        // Update currently opened trek

                if (this.trekDetails) {

                    this.trekDetails.trek_status =
                        data.trek_status;

                }


            // Refresh My Treks list

                await this.fetchMyTreks();


                    return data;

            } catch (error) {

                console.error(
                    "Update Trek Status Error:",
                    error
                );

                this.error =
                    error.message;

                throw error;

            } finally {

                this.loading = false;

            }

        },

        
        async fetchNotifications() {
            try {

                const response = await apiRequest(
                    "/api/notifications",
                    "GET"
                )

                return response

            } catch (error) {

                console.error("Notifications Error:", error)

            throw error
            }
        },

        async markNotificationRead(notificationId) {
            try {

                const response = await apiRequest(
                    `/api/notification/${notificationId}/read`,
                    {
                        method: "PUT"
                    }
                )

            // frontend list update
                 const notification =
                    this.notifications.find(
                    n => n.notification_id === notificationId
                )

                if (notification) {
                    notification.is_read = true
                }

                    return response

            } catch (error) {

                console.error(
                    "Mark Notification Error:",
                    error
                )

            throw error
            }
        },
        async fetchStaffBookings() {

            this.loading = true;
            this.error = "";

            try {

                const data = await apiRequest(
                    "/api/staff/bookings",
                    "GET"
                );

                this.bookings = data.bookings || [];

                return data;

            } catch (error) {

                    console.error(
                    "Staff Bookings Error:",
                    error
                );

                this.error =
                    error.message || "Failed to fetch bookings";

            throw error;

            } finally {

                this.loading = false;

            }
        },

        async fetchTrekkers(trekId) {

            try {

                this.loading = true
                this.error = null

                const response = await apiRequest(
                    `/api/staff/trek/${trekId}/trekkers`,
                        "GET"
                )

                console.log("Trekkers Response:", response)

                this.trekkers = response.trekkers || []

                return response

            } catch (error) {

                console.error("Trekkers Error:", error)

                this.error = error.message || "Failed to fetch trekkers"

                this.trekkers = []

                throw error

            } finally {

                this.loading = false

            }

        },

        async fetchProfile() {

            try {

                this.loading = true
                this.error = null

                const response = await apiRequest(
                    "/api/profile",
                    "GET"
                )

                console.log("Profile Response:", response)

                this.profile = response.profile || null

                return response

            } catch (error) {

                console.error(
                    "Profile Error:",
                    error
                )

                this.error =
                    error.message || "Failed to fetch profile"

                throw error

            } finally {

                this.loading = false

            }

        },

        async updateStaffProfile(profileData) {

            try {

                this.loading = true
                this.error = null

                const response = await apiRequest(
                    "/api/staff/update-profile",
                    "PUT",
                    profileData
                )

                console.log(
                    "Update Profile Response:",
                    response
                )

                return response

            } catch (error) {

                console.error(
                "Update Profile Error:",
                    error
                )   

                this.error =
                    error.message || "Failed to update profile"

            throw error

            } finally {

                this.loading = false

            }

        },

        async fetchStaffTrekHistory() {

            try {

                this.loading = true
                this.error = null

                const response = await apiRequest(
                    "/api/staff/trek-history",
                    "GET"
                )

                console.log(
                    "Staff Trek History Response:",
                    response
                )

                this.history = response.trek_history || []

                return response

            } catch (error) {

                console.error(
                    "Trek History Error:",
                        error
                )

                this.error =
                    error.message ||
                    "Failed to fetch trek history"

            throw error

            } finally {

                this.loading = false

            }

        },

    }

});