<script setup>

import { onMounted } from "vue"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

import { useTrekkerStore } from "@/stores/trekker"

const trekkerStore = useTrekkerStore()


onMounted(async () => {

    try {

        await trekkerStore.fetchTrekkerDashboard()
        await trekkerStore.fetchTreks()

    } catch (error) {

        console.error(
            "Dashboard Error:",
            error
        )

    }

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


            <!-- ================= PAGE HEADER ================= -->

            <div class="page-header">

                <div>

                    <h1>
                        Trekker Dashboard
                    </h1>

                    <p>
                        Welcome back! Manage your treks and bookings from here.
                    </p>

                </div>

            </div>


            <!-- ================= ERROR ================= -->

            <div
                v-if="trekkerStore.error"
                class="error-message"
            >

                {{ trekkerStore.error }}

            </div>


            <!-- ================= LOADING ================= -->

            <div
                v-if="trekkerStore.loading"
                class="loading-message"
            >

                Loading dashboard...

            </div>


            <!-- ================= DASHBOARD ================= -->

            <div
                v-else
                class="dashboard-content"
            >


                <!-- ================= STATS ================= -->

                <div class="stats-grid">


                    <!-- TOTAL BOOKINGS -->

                    <div class="stat-card">

                        <div class="stat-icon">
                            🎟️
                        </div>

                        <div class="stat-info">

                            <h3>
                                {{ trekkerStore.totalBookings }}
                            </h3>

                            <p>
                                Total Bookings
                            </p>

                        </div>

                    </div>


                    <!-- UPCOMING TREKS -->

                    <div class="stat-card">

                        <div class="stat-icon">
                            🏔️
                        </div>

                        <div class="stat-info">

                            <h3>
                                {{ trekkerStore.upcomingTreks }}
                            </h3>

                            <p>
                                Upcoming Treks
                            </p>

                        </div>

                    </div>


                    <!-- COMPLETED TREKS -->

                    <div class="stat-card">

                        <div class="stat-icon">
                            ✅
                        </div>

                        <div class="stat-info">

                            <h3>
                                {{ trekkerStore.completedTreks }}
                            </h3>

                            <p>
                                Completed Treks
                            </p>

                        </div>

                    </div>


                    <!-- PENDING BOOKINGS -->

                    <div class="stat-card">

                        <div class="stat-icon">
                            ⏳
                        </div>

                        <div class="stat-info">

                            <h3>
                                {{ trekkerStore.pendingBookings }}
                            </h3>

                            <p>
                                Pending Bookings
                            </p>

                        </div>

                    </div>


                    <!-- PAYMENTS -->

                    <div class="stat-card">

                        <div class="stat-icon">
                            💳
                        </div>

                        <div class="stat-info">

                            <h3>
                                {{ trekkerStore.totalPayments }}
                            </h3>

                            <p>
                                Payments
                            </p>

                        </div>

                    </div>


                    <!-- NOTIFICATIONS -->

                    <div class="stat-card notification-card">

                        <div class="stat-icon">
                            🔔
                        </div>

                        <div class="stat-info">

                            <h3>
                                {{ trekkerStore.unreadNotifications }}
                            </h3>

                            <p>
                                Unread Notifications
                            </p>

                        </div>

                    </div>


                </div>


                <!-- ================= WELCOME CARD ================= -->

                <div class="welcome-card">

                    <div>

                        <h2>
                            Your Adventure Starts Here 🏔️
                        </h2>

                        <p>
                            Explore amazing treks, manage your bookings,
                            make payments and keep track of your trekking
                            adventures from your TrekMate dashboard.
                        </p>

                    </div>


                    <router-link
                        to="/treks"
                        class="explore-btn"
                    >

                        Explore Treks

                    </router-link>

                </div>


               

               <!-- ================= UPCOMING TREKS ================= -->

<div class="section">

    <div class="section-header">

        <div>

            <h2>
                Upcoming Treks
            </h2>

            <p>
                Explore upcoming adventures
            </p>

        </div>

    </div>


    <!-- UPCOMING TREKS LIST -->

    <div
        v-if="trekkerStore.upcomingTrekList.length"
        class="upcoming-treks-list"
    >

        <div
            v-for="trek in trekkerStore.upcomingTrekList"
            :key="trek.trek_id"
            class="upcoming-card"
        >

            <div class="upcoming-info">

                <h3>
                    {{ trek.trek_name }}
                </h3>

                <p>
                    📍 {{ trek.location }}
                </p>

                <p>
                    📅 {{ trek.start_date }}
                </p>

                <p>
                    ⏱️ {{ trek.duration }}
                </p>

            </div>


            <div class="upcoming-right">

                <strong>
                    ₹{{ trek.price }}
                </strong>

                <span class="slots">
                    {{ trek.available_slots }}
                    slots
                </span>

            </div>

        </div>

    </div>


    <!-- NO TREKS -->

    <div
        v-else
        class="empty-message"
    >

        No upcoming treks available.

    </div>

</div>
                
                <!-- ================= AVAILABLE TREKS ================= -->

<div class="section">

    <div class="section-header">

        <div>

            <h2>
                Available Treks
            </h2>

            <p>
                Explore your next adventure
            </p>

        </div>

    </div>


    <div
        v-if="trekkerStore.treks.length"
        class="treks-grid"
    >

        <div
            v-for="trek in trekkerStore.treks"
            :key="trek.trek_id"
            class="trek-card"
        >

            <div class="trek-image">

                🏔️

            </div>


            <div class="trek-card-body">

                <h3>
                    {{ trek.trek_name }}
                </h3>

                <p class="trek-location">
                    📍 {{ trek.location }}
                </p>

                <p class="trek-description">
                    {{ trek.description }}
                </p>


                <div class="trek-info">

                    <span>
                        🥾 {{ trek.difficulty }}
                    </span>

                    <span>
                        ⏱️ {{ trek.duration }}
                    </span>

                </div>


                <div class="trek-bottom">

                    <strong>
                        ₹{{ trek.price }}
                    </strong>

                    <span
                        class="slots"
                    >
                        {{ trek.available_slots }}
                        slots
                    </span>

                </div>


                <router-link
                    :to="`/treks/${trek.trek_id}`"
                    class="view-trek-btn"
                >

                    View Trek

                </router-link>

            </div>

        </div>

    </div>


    <div
        v-else
        class="empty-message"
    >

        No treks available right now.

    </div>

</div>


                <!-- ================= QUICK ACTIONS ================= -->

                <div class="section">

                    <div class="section-header">

                        <h2>
                            Quick Actions
                        </h2>

                    </div>


                    <div class="quick-actions">


                        <router-link
                            to="/trekker/treks"
                            class="action-card"
                        >

                            <span>
                                🏔️
                            </span>

                            <div>

                                <h3>
                                    Explore Treks
                                </h3>

                                <p>
                                    Find your next adventure
                                </p>

                            </div>

                        </router-link>


                        <router-link
                            to="/trekker/bookings"
                            class="action-card"
                        >

                            <span>
                                🎟️
                            </span>

                            <div>

                                <h3>
                                    My Bookings
                                </h3>

                                <p>
                                    Manage your bookings
                                </p>

                            </div>

                        </router-link>


                        <router-link
                            to="/trekker/profile"
                            class="action-card"
                        >

                            <span>
                                👤
                            </span>

                            <div>

                                <h3>
                                    My Profile
                                </h3>

                                <p>
                                    Update your information
                                </p>

                            </div>

                        </router-link>


                        <router-link
                            to="/trekker/notifications"
                            class="action-card"
                        >

                            <span>
                                🔔
                            </span>

                            <div>

                                <h3>
                                    Notifications
                                </h3>

                                <p>
                                    Check your notifications
                                </p>

                            </div>

                        </router-link>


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


.trekker-content {
    margin-left: 250px;
    padding: 90px 35px 40px;
    min-height: 100vh;
    box-sizing: border-box;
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
    margin: 8px 0 0;
    color: #6b7280;
    font-size: 15px;
}


.error-message {
    background: #fee2e2;
    color: #b91c1c;
    border: 1px solid #fecaca;
    padding: 14px 18px;
    border-radius: 10px;
    margin-bottom: 20px;
}


.loading-message {
    padding: 50px;
    text-align: center;
    color: #6b7280;
    font-size: 16px;
}


.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin-bottom: 30px;
}


.stat-card {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 16px;
    padding: 22px;
    display: flex;
    align-items: center;
    gap: 18px;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.05);
    transition: 0.25s ease;
}

.stat-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 25px rgba(0, 0, 0, 0.08);
}



.stat-icon {
    width: 52px;
    height: 52px;
    border-radius: 14px;
    background: #eef2ff;

    display: flex;
    align-items: center;
    justify-content: center;

    font-size: 25px;
    flex-shrink: 0;
}


.stat-info h3 {
    margin: 0;
    font-size: 27px;
    font-weight: 700;
    color: #111827;
}

.stat-info p {
    margin: 5px 0 0;
    color: #6b7280;
    font-size: 14px;
}


.notification-card {
    border-left: 4px solid #6366f1;
}


.welcome-card {
    background: linear-gradient(
        135deg,
        #4f46e5,
        #6366f1
    );

    color: white;
    border-radius: 18px;
    padding: 30px;

    display: flex;
    justify-content: space-between;
    align-items: center;

    gap: 25px;
    margin-bottom: 32px;

    box-shadow: 0 8px 25px rgba(79, 70, 229, 0.2);
}

.welcome-card h2 {
    margin: 0 0 10px;
    font-size: 25px;
}

.welcome-card p {
    margin: 0;
    max-width: 650px;
    line-height: 1.6;
    font-size: 15px;
    opacity: 0.92;
}


.explore-btn {
    background: white;
    color: #4f46e5;

    padding: 12px 20px;
    border-radius: 10px;

    text-decoration: none;
    font-weight: 600;
    white-space: nowrap;

    transition: 0.2s ease;
}

.explore-btn:hover {
    transform: translateY(-2px);
    background: #f8fafc;
}


.section {
    margin-bottom: 30px;
}

.section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;

    margin-bottom: 15px;
}

.section-header h2 {
    margin: 0;
    font-size: 21px;
    color: #1f2937;
}

.view-all {
    color: #4f46e5;
    text-decoration: none;
    font-size: 14px;
    font-weight: 600;
}

.view-all:hover {
    text-decoration: underline;
}



.upcoming-card {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 15px;

    padding: 22px;

    display: flex;
    justify-content: space-between;
    align-items: center;

    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.05);
}

.upcoming-info h3 {
    margin: 0 0 12px;
    color: #1f2937;
    font-size: 19px;
}

.upcoming-info p {
    margin: 7px 0;
    color: #6b7280;
    font-size: 14px;
}


.booking-status {
    background: #dcfce7;
    color: #15803d;

    padding: 7px 14px;
    border-radius: 20px;

    font-size: 12px;
    font-weight: 600;

    text-transform: capitalize;
}


.empty-message {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 15px;

    padding: 35px;
    text-align: center;

    color: #9ca3af;
}


.quick-actions {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 18px;
}

.action-card {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 15px;

    padding: 20px;

    display: flex;
    align-items: center;
    gap: 16px;

    text-decoration: none;

    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.04);

    transition: 0.25s ease;
}

.action-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.08);
}

.action-card > span {
    width: 48px;
    height: 48px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 12px;
    background: #eef2ff;

    font-size: 23px;
}

.action-card h3 {
    margin: 0 0 5px;
    color: #1f2937;
    font-size: 16px;
}

.action-card p {
    margin: 0;
    color: #9ca3af;
    font-size: 13px;
}


@media (max-width: 1000px) {

    .stats-grid {
        grid-template-columns: repeat(2, 1fr);
    }

}


@media (max-width: 800px) {

    .trekker-content {
        margin-left: 0;
        padding: 90px 20px 30px;
    }

    .welcome-card {
        flex-direction: column;
        align-items: flex-start;
    }

    .quick-actions {
        grid-template-columns: 1fr;
    }

}


@media (max-width: 600px) {

    .stats-grid {
        grid-template-columns: 1fr;
    }

    .page-header h1 {
        font-size: 25px;
    }

    .upcoming-card {
        flex-direction: column;
        align-items: flex-start;
        gap: 15px;
    }

}


.treks-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
    margin-top: 20px;
}



.trek-card {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 18px;
    overflow: hidden;

    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);

    transition: all 0.25s ease;
}

.trek-card:hover {
    transform: translateY(-5px);

    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.10);
}


.trek-image {
    height: 180px;

    display: flex;
    align-items: center;
    justify-content: center;

    font-size: 65px;

    background:
        linear-gradient(
            135deg,
            #dbeafe,
            #dcfce7
        );

    overflow: hidden;
}


.trek-card-body {
    padding: 20px;
}


.trek-card-body h3 {
    margin: 0 0 8px;

    font-size: 20px;
    font-weight: 700;

    color: #1f2937;
}


.trek-location {
    margin: 0 0 12px;

    color: #6b7280;
    font-size: 14px;
}


.trek-description {
    margin: 0 0 16px;

    color: #6b7280;
    font-size: 14px;

    line-height: 1.5;

    min-height: 42px;
}


.trek-info {
    display: flex;
    gap: 10px;

    margin-bottom: 18px;
}

.trek-info span {
    background: #f3f4f6;

    color: #4b5563;

    padding: 7px 10px;

    border-radius: 8px;

    font-size: 12px;
}



.trek-bottom {
    display: flex;

    justify-content: space-between;
    align-items: center;

    margin-bottom: 16px;
}

.trek-bottom strong {
    font-size: 21px;
    color: #111827;
}

.slots {
    background: #dcfce7;

    color: #15803d;

    padding: 6px 10px;

    border-radius: 8px;

    font-size: 12px;
    font-weight: 600;
}


.view-trek-btn {
    display: block;

    width: 100%;

    box-sizing: border-box;

    text-align: center;

    padding: 11px 15px;

    border-radius: 10px;

    background: #4f46e5;
    color: white;

    text-decoration: none;

    font-size: 14px;
    font-weight: 600;

    transition: 0.2s ease;
}

.view-trek-btn:hover {
    background: #4338ca;
    transform: translateY(-1px);
}

.section-header {
    margin-bottom: 5px;
}

.section-header h2 {
    margin: 0;

    color: #1f2937;

    font-size: 22px;
    font-weight: 700;
}

.section-header p {
    margin: 6px 0 0;

    color: #6b7280;

    font-size: 14px;
}



@media (max-width: 1100px) {

    .treks-grid {
        grid-template-columns: repeat(2, 1fr);
    }

}


@media (max-width: 700px) {

    .treks-grid {
        grid-template-columns: 1fr;
    }

}

</style>