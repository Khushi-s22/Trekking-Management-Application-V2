<script setup>

import { onMounted } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { useStaffStore } from "@/stores/staff";


// ================= STORE =================

const staffStore = useStaffStore();


// ================= PAGE LOAD =================

onMounted(async () => {

    await staffStore.fetchDashboard();

});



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


                <!-- ================= PAGE HEADER ================= -->

                <div class="page-header">

                    <div>

                        <h1>
                            Staff Dashboard
                        </h1>

                        <p>
                            Manage your assigned treks and trekkers
                        </p>

                    </div>

                </div>



                <!-- ================= ERROR ================= -->

                <div
                    v-if="staffStore.error"
                    class="error-message"
                >

                    {{ staffStore.error }}

                </div>



                <!-- ================= LOADING ================= -->

                <div
                    v-if="staffStore.loading"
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


                        <!-- ASSIGNED TREKS -->

                        <div class="stat-card">

                            <div class="stat-icon">
                                🏔️
                            </div>

                            <div class="stat-info">

                                <h3>
                                    {{ staffStore.assignedTreks }}
                                </h3>

                                <p>
                                    Assigned Treks
                                </p>

                            </div>

                        </div>



                        <!-- UPCOMING -->

                        <div class="stat-card">

                            <div class="stat-icon">
                                📅
                            </div>

                            <div class="stat-info">

                                <h3>
                                    {{ staffStore.upcomingTreks }}
                                </h3>

                                <p>
                                    Upcoming Treks
                                </p>

                            </div>

                        </div>



                        <!-- ONGOING -->

                        <div class="stat-card">

                            <div class="stat-icon">
                                🥾
                            </div>

                            <div class="stat-info">

                                <h3>
                                    {{ staffStore.ongoingTreks }}
                                </h3>

                                <p>
                                    Ongoing Treks
                                </p>

                            </div>

                        </div>



                        <!-- COMPLETED -->

                        <div class="stat-card">

                            <div class="stat-icon">
                                ✅
                            </div>

                            <div class="stat-info">

                                <h3>
                                    {{ staffStore.completedTreks }}
                                </h3>

                                <p>
                                    Completed Treks
                                </p>

                            </div>

                        </div>



                        <!-- TOTAL TREKKERS -->

                        <div class="stat-card">

                            <div class="stat-icon">
                                👥
                            </div>

                            <div class="stat-info">

                                <h3>
                                    {{ staffStore.totalTrekkers }}
                                </h3>

                                <p>
                                    Total Trekkers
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
                                    {{ staffStore.unreadNotifications }}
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
                                Welcome to TrekMate 👋
                            </h2>

                            <p>
                                Keep track of your assigned treks,
                                trekkers and upcoming activities
                                from your dashboard.
                            </p>

                        </div>

                    </div>


                </div>


            </main>

        </div>

    </div>

</template>

<style scoped>


.body {
    display: flex;
    min-height: calc(100vh - 80px);
    background: #f5f7fb;
}


.staff-content {
    flex: 1;
    margin-left: 323px;
    padding: 110px 40px 40px;
    min-height: 100vh;
    box-sizing: border-box;
}

.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 38px;
    font-weight: 600;
    color: #123d27;
}

.page-header p {
    margin: 8px 0 0;
    font-size: 17px;
    color: #6b7280;
}


.error-message {
    padding: 15px 18px;
    margin-bottom: 25px;
    border-radius: 10px;
    background: #fee2e2;
    color: #b91c1c;
    font-size: 14px;
}


.loading-message {
    min-height: 250px;
    display: flex;
    align-items: center;
    justify-content: center;

    color: #6b7280;
    font-size: 17px;
}



.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 22px;
}



.stat-card {
    background: white;
    border-radius: 18px;
    padding: 25px;

    display: flex;
    align-items: center;
    gap: 18px;

    min-height: 125px;

    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}


.stat-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.09);
}


.stat-icon {
    width: 60px;
    height: 60px;

    border-radius: 16px;

    background: #e7f5ed;

    display: flex;
    align-items: center;
    justify-content: center;

    font-size: 28px;

    flex-shrink: 0;
}


.stat-info h3 {
    margin: 0;

    font-size: 32px;
    font-weight: 600;

    color: #123d27;
}


.stat-info p {
    margin: 5px 0 0;

    font-size: 14px;

    color: #6b7280;
}


.notification-card {
    border-left: 4px solid #f59e0b;
}


.notification-card .stat-icon {
    background: #fff7ed;
}


.welcome-card {
    margin-top: 30px;

    background: #075f2f;
    color: white;

    border-radius: 20px;

    padding: 30px;

    box-shadow: 0 6px 25px rgba(0, 0, 0, 0.08);
}


.welcome-card h2 {
    margin: 0 0 10px;

    font-size: 25px;
    font-weight: 600;
}


.welcome-card p {
    margin: 0;

    max-width: 700px;

    font-size: 15px;
    line-height: 1.7;

    color: rgba(255, 255, 255, 0.9);
}


@media (max-width: 1200px) {

    .stats-grid {
        grid-template-columns: repeat(2, 1fr);
    }

}


@media (max-width: 1000px) {

    .staff-content {
        margin-left: 280px;
        padding: 105px 25px 30px;
    }

}


@media (max-width: 700px) {

    .staff-content {
        margin-left: 0;
        padding: 100px 15px 25px;
    }

    .stats-grid {
        grid-template-columns: 1fr;
    }

    .page-header h1 {
        font-size: 30px;
    }

    .stat-card {
        padding: 20px;
    }

    .welcome-card {
        padding: 25px;
    }

}

</style>