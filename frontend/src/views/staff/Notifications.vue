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

    <div class="staff-page">

        <!-- ================= NAVBAR ================= -->

        <Navbar />


        <div class="body">

            <!-- ================= SIDEBAR ================= -->

            <Sidebar />


            <!-- ================= MAIN CONTENT ================= -->

            <main class="staff-content">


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

                    {{error }}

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
                        v-for="notification in notifications"
                        :key="notification.notification_id"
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


.staff-page {
    min-height: 100vh;
    background: var(--bg-color, #f5f7fb);
    color: var(--text-color, #1f2937);
}


.body {
    display: flex;
    min-height: calc(100vh - 70px);
}



.staff-content {
    flex: 1;
    padding: 35px 40px;
    margin-left: 250px;
    width: calc(100% - 250px);
}



.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 30px;
    font-weight: 700;
    color: var(--text-color, #1f2937);
}

.page-header p {
    margin-top: 8px;
    margin-bottom: 0;
    color: #7b8494;
    font-size: 15px;
}


.error-message {
    background: #fee2e2;
    color: #b91c1c;
    border: 1px solid #fecaca;
    padding: 14px 18px;
    border-radius: 10px;
    margin-bottom: 20px;
    font-size: 14px;
}


.loading-message {
    background: white;
    border-radius: 14px;
    padding: 35px;
    text-align: center;
    color: #6b7280;
    font-size: 15px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.05);
}



.empty-message {
    background: var(--card-bg, white);
    border-radius: 16px;
    padding: 60px 30px;
    text-align: center;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.05);
}

.empty-icon {
    width: 70px;
    height: 70px;
    margin: 0 auto 20px;

    display: flex;
    align-items: center;
    justify-content: center;

    background: #eef2ff;
    border-radius: 50%;

    font-size: 30px;
}

.empty-message h2 {
    margin: 0 0 8px;
    font-size: 20px;
}

.empty-message p {
    margin: 0;
    color: #8a93a3;
    font-size: 14px;
}



.notification-list {
    display: flex;
    flex-direction: column;
    gap: 16px;
}


.notification-card {
    display: flex;
    align-items: flex-start;
    gap: 18px;

    background: var(--card-bg, white);

    padding: 22px 24px;

    border-radius: 14px;

    border: 1px solid #e8ebf0;

    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.04);

    transition: all 0.2s ease;
}

.notification-card:hover {
    transform: translateY(-2px);

    box-shadow:
        0 8px 25px rgba(0, 0, 0, 0.08);
}



.notification-card.unread {
    border-left: 4px solid #4f46e5;
    background: #fafaff;
}



.notification-icon {
    min-width: 48px;
    height: 48px;

    display: flex;
    align-items: center;
    justify-content: center;

    background: #eef2ff;

    border-radius: 12px;

    font-size: 21px;
}




.notification-content {
    flex: 1;
    min-width: 0;
}


.notification-top {
    display: flex;
    align-items: center;
    gap: 10px;

    margin-bottom: 8px;
}

.notification-top h3 {
    margin: 0;

    font-size: 16px;
    font-weight: 600;

    color: var(--text-color, #1f2937);
}


.unread-badge {
    background: #4f46e5;
    color: white;

    font-size: 11px;
    font-weight: 600;

    padding: 4px 9px;

    border-radius: 20px;
}



.notification-message {
    margin: 0 0 8px;

    color: var(--text-color, #374151);

    font-size: 14px;
    line-height: 1.6;
}



.notification-date {
    margin: 0;

    color: #9299a6;

    font-size: 12px;
}


.read-btn {
    margin-top: 14px;

    padding: 8px 14px;

    border: none;
    border-radius: 8px;

    background: #4f46e5;
    color: white;

    font-size: 12px;
    font-weight: 600;

    cursor: pointer;

    transition: all 0.2s ease;
}

.read-btn:hover {
    background: #4338ca;
    transform: translateY(-1px);
}


.read-text {
    display: inline-block;

    margin-top: 12px;

    color: #16a34a;

    font-size: 12px;
    font-weight: 600;
}


.dark .staff-page {
    background: #111827;
    color: #f3f4f6;
}

.dark .notification-card,
.dark .empty-message,
.dark .loading-message {
    background: #1f2937;
    border-color: #374151;
}

.dark .notification-card.unread {
    background: #20263a;
}

.dark .page-header h1,
.dark .notification-top h3,
.dark .notification-message {
    color: #f3f4f6;
}

.dark .page-header p,
.dark .notification-date,
.dark .empty-message p {
    color: #9ca3af;
}

.dark .notification-icon {
    background: #312e81;
}

.dark .loading-message {
    color: #d1d5db;
}


@media (max-width: 900px) {

    .staff-content {
        margin-left: 0;
        width: 100%;
        padding: 25px;
    }

}


@media (max-width: 600px) {

    .staff-content {
        padding: 20px 15px;
    }

    .page-header h1 {
        font-size: 24px;
    }

    .notification-card {
        padding: 18px;
        gap: 12px;
    }

    .notification-icon {
        min-width: 40px;
        height: 40px;
        font-size: 18px;
    }

}
</style>