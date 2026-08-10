<script setup>

import { ref, onMounted } from "vue"
import { apiRequest } from "@/services/api"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"


const notifications = ref([])

const loading = ref(false)
const error = ref("")


// ================= FETCH NOTIFICATIONS =================

const fetchNotifications = async () => {

    try {

        loading.value = true
        error.value = ""

        const response = await apiRequest(
            "/api/notifications",
            "GET",
            null,
            true
        )

        console.log(
            "Notifications Response:",
            response
        )

        notifications.value =
            response.notifications || []

    } catch (err) {

        console.error(
            "Notifications Error:",
            err
        )

        error.value =
            err.message ||
            "Failed to load notifications"

    } finally {

        loading.value = false

    }

}


// ================= MARK AS READ =================

const markAsRead = async (notification) => {

    // Already read
    if (
        notification.is_read === true ||
        notification.is_read === 1
    ) {
        return
    }

    try {

        await apiRequest(

            `/api/notification/${notification.notification_id}/read`,

            "PUT",

            null,

            true

        )

        // Update UI immediately

        notification.is_read = true

    } catch (err) {

        console.error(
            "Mark Notification Error:",
            err
        )

    }

}


// ================= LOAD =================

onMounted(() => {

    fetchNotifications()

})

</script>

<template>

    <div class="trekker-page">

        <!-- ================= NAVBAR ================= -->

        <Navbar />


        <div class="body">

            <!-- ================= SIDEBAR ================= -->

            <Sidebar />


            <!-- ================= MAIN CONTENT ================= -->

            <main class="trekker-content">


                <!-- PAGE HEADER -->

                <div class="page-header">

                    <div>

                        <h1>
                            Notifications
                        </h1>

                        <p>
                            Stay updated with your TrekMate activities
                        </p>

                    </div>

                </div>


                <!-- ERROR -->

                <div
                    v-if="error"
                    class="error-message"
                >

                    {{ error }}

                </div>


                <!-- LOADING -->

                <div
                    v-if="loading"
                    class="loading-message"
                >

                    Loading notifications...

                </div>


                <!-- EMPTY -->

                <div
                    v-else-if="
                        notifications.length === 0
                    "
                    class="empty-message"
                >

                    <div class="empty-icon">
                        🔔
                    </div>

                    <h2>
                        No Notifications
                    </h2>

                    <p>
                        You don't have any notifications right now.
                    </p>

                </div>


                <!-- NOTIFICATIONS -->

                <div
                    v-else
                    class="notification-list"
                >


                    <div
                        v-for="
                            notification in
                            notifications
                        "
                        :key="
                            notification.notification_id
                        "
                        class="notification-card"
                        :class="{
                            unread: !notification.is_read
                        }"
                    >


                        <!-- ICON -->

                        <div class="notification-icon">

                            🔔

                        </div>


                        <!-- CONTENT -->

                        <div class="notification-content">

                            <div class="notification-top">

                                <h3>
                                    Notification
                                </h3>


                                <span
                                    v-if="!notification.is_read"
                                    class="unread-badge"
                                >
                                    New
                                </span>

                            </div>


                            <p class="notification-message">

                                {{ notification.message }}

                            </p>


                            <p class="notification-date">

                                {{ notification.created_at }}

                            </p>


                            <!-- MARK READ -->

                            <button
                                v-if="!notification.is_read"
                                type="button"
                                class="read-btn"
                                @click="
                                    markAsRead(
                                        notification
                                    )
                                "
                            >

                                Mark as read

                            </button>


                            <span
                                v-else
                                class="read-text"
                            >

                                ✓ Read

                            </span>

                        </div>

                    </div>

                </div>


            </main>

        </div>

    </div>

</template>

<style scoped>


.trekker-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
    min-height: 100vh;
}


.trekker-content {
    flex: 1;
    margin-left: 250px;
    padding: 100px 35px 35px;
}


.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 30px;
    font-weight: 700;
    color: #1f2937;
}

.page-header p {
    margin-top: 7px;
    color: #6b7280;
    font-size: 15px;
}


.notification-list {
    display: flex;
    flex-direction: column;
    gap: 16px;
    max-width: 900px;
}


.notification-card {
    display: flex;
    align-items: flex-start;
    gap: 18px;

    padding: 20px;

    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 12px;

    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);

    transition: 0.2s ease;
}

.notification-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 7px 18px rgba(0, 0, 0, 0.08);
}



.notification-card.unread {
    border-left: 4px solid #2563eb;
    background: #f8fbff;
}


.notification-icon {
    width: 45px;
    height: 45px;

    flex-shrink: 0;

    display: flex;
    align-items: center;
    justify-content: center;

    background: #e8f0ff;
    border-radius: 50%;

    font-size: 21px;
}



.notification-content {
    flex: 1;
}

.notification-top {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 8px;
}

.notification-top h3 {
    margin: 0;
    font-size: 17px;
    font-weight: 600;
    color: #1f2937;
}


.unread-badge {
    padding: 4px 9px;

    border-radius: 20px;

    background: #dbeafe;
    color: #1d4ed8;

    font-size: 11px;
    font-weight: 600;
}



.notification-message {
    margin: 0 0 10px;

    color: #4b5563;

    font-size: 14px;
    line-height: 1.6;
}


.notification-date {
    margin: 0 0 12px;

    color: #9ca3af;

    font-size: 12px;
}


.read-btn {
    border: none;

    padding: 7px 13px;

    border-radius: 6px;

    background: #2563eb;
    color: white;

    font-size: 12px;
    font-weight: 600;

    cursor: pointer;

    transition: 0.2s ease;
}

.read-btn:hover {
    background: #1d4ed8;
}


.read-text {
    color: #16a34a;
    font-size: 12px;
    font-weight: 600;
}


.loading-message {
    max-width: 900px;

    padding: 40px;

    text-align: center;

    color: #6b7280;
}


.error-message {
    max-width: 900px;

    margin-bottom: 20px;

    padding: 14px 18px;

    border-radius: 8px;

    background: #fee2e2;
    color: #b91c1c;

    font-size: 14px;
}


.empty-message {
    max-width: 900px;

    padding: 60px 30px;

    text-align: center;

    background: white;

    border-radius: 12px;

    border: 1px solid #e5e7eb;
}

.empty-icon {
    font-size: 45px;
    margin-bottom: 15px;
}

.empty-message h2 {
    margin: 0 0 8px;

    font-size: 21px;

    color: #1f2937;
}

.empty-message p {
    margin: 0;

    color: #6b7280;
}


.dark .trekker-page {
    background: #111827;
}

.dark .page-header h1 {
    color: #f9fafb;
}

.dark .page-header p {
    color: #9ca3af;
}

.dark .notification-card {
    background: #1f2937;
    border-color: #374151;
}

.dark .notification-card.unread {
    background: #172033;
}

.dark .notification-top h3 {
    color: #f9fafb;
}

.dark .notification-message {
    color: #d1d5db;
}

.dark .notification-date {
    color: #9ca3af;
}

.dark .empty-message {
    background: #1f2937;
    border-color: #374151;
}

.dark .empty-message h2 {
    color: #f9fafb;
}

.dark .empty-message p {
    color: #9ca3af;
}



@media (max-width: 900px) {

    .trekker-content {
        margin-left: 0;
        padding: 95px 20px 25px;
    }

    .notification-card {
        padding: 16px;
    }

}


@media (max-width: 600px) {

    .notification-card {
        gap: 12px;
    }

    .notification-icon {
        width: 38px;
        height: 38px;
        font-size: 18px;
    }

    .page-header h1 {
        font-size: 25px;
    }

}
</style>