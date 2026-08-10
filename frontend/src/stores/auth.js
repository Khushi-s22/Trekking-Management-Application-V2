import { defineStore } from "pinia";
import { apiRequest } from "@/services/api";

export const useAuthStore = defineStore("auth", {

    state: () => ({
        token: localStorage.getItem("token") || "",
        role: localStorage.getItem("role") || "",
        userId: localStorage.getItem("userId") || "",
        loading: false,
        error: "",
        profile: null,
        notifications: [],
        unreadCount: 0,
        search: ""
    }),

    getters: {
        isLoggedIn: (state) => !!state.token,
        isAdmin: (state) => state.role === "admin",
        isStaff: (state) => state.role === "staff",
        isTrekker: (state) => state.role === "trekker",
        userName: (state) => {
            return state.profile?.name || "";
        }
    },

    actions: {

        async login(email, password) {

            this.loading = true;
            this.error = "";

            try {

                const data = await apiRequest(
                    "/api/login",
                    "POST",
                    {
                        email,
                        password
                    },
                    false
                );

                this.token = data.access_token;
                this.role = data.role;
                this.userId = data.user_id;

                localStorage.setItem(
                    "token",
                    data.access_token
                );

                localStorage.setItem(
                    "role",
                    data.role
                );

                localStorage.setItem(
                    "userId",
                    data.user_id
                );

                return true;

            }
            catch (error) {

                this.error = error.message;

                return false;

            }
            finally {

                this.loading = false;

            }

        },

        async register(userData) {
            this.loading = true;
            this.error = "";

            try {
                const data = await apiRequest(

                    "/api/register",
                    "POST",
                    userData,
                    false
                );
                return true;

            }

            catch (error) {
                this.error = error.message;
                return false;
            }

            finally {

                this.loading = false;
            }
        },

        async logout() {

            try {
                await apiRequest(
                    "/api/logout",
                    "POST"
                );
            }

            catch (error) {

                console.log(error);
            }

            this.token = "";
            this.role = "";
            this.userId = "";

            this.profile = null;

            this.notifications = [];

            this.unreadCount = 0;

            localStorage.removeItem("token");
            localStorage.removeItem("role");
            localStorage.removeItem("userId");

        },

        async fetchProfile() {

            try {

                const data = await apiRequest(
                    "/api/profile"
                );

            this.profile = data.profile;

            }

            catch (error) {

                this.error = error.message;

            }

        },

        async fetchNotifications() {

            try {

                const data = await apiRequest(
                    "/api/notifications"
                );

            this.notifications = data.notifications;

            this.unreadCount =
                data.unread_notifications;

            }

            catch (error) {

                this.error = error.message;

            }

        },

        async markNotificationRead(id) {

            try {

                await apiRequest(
                    `/api/notification/${id}/read`,

                    "PUT"

                );

                await this.fetchNotifications();

            }

            catch (error) {

                this.error = error.message;

            }

        },

        setSearch(value) {

            this.search = value;

        }

    }

});