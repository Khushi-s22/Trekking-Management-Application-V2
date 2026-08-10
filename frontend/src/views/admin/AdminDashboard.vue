<script setup>

import { onMounted } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { useAdminStore } from "@/stores/admin";


// Pinia store
const adminStore = useAdminStore();


// Dashboard API call
onMounted(() => {

    adminStore.fetchDashboard();

});

</script> 

<template>

<div class="dashboard">

    <!-- Navbar -->
    <Navbar />


    <div class="body">

        <!-- Sidebar -->
        <Sidebar />


        <!-- Main Content -->
        <div class="content">

            <!-- Dashboard Header -->
            <div class="dashboard-header">

                <h1>
                    Admin Dashboard 👋
                </h1>

                <p>
                    Welcome to TrekMate Management System
                </p>

            </div>


            <!-- Loading -->
            <div
                v-if="adminStore.loading"
                class="loading"
            >
                Loading dashboard...
            </div>


            <!-- Error -->
            <div
                v-else-if="adminStore.error"
                class="error"
            >
                {{ adminStore.error }}
            </div>


            <!-- Dashboard Cards -->
            <div
                v-else
                class="dashboard-cards"
            >


                <!-- Total Users -->
                <div class="dashboard-card">

                    <div class="card-icon">
                        👥
                    </div>

                    <div>
                        <h3>
                            {{ adminStore.totalUsers }}
                        </h3>

                        <p>
                            Total Users
                        </p>
                    </div>

                </div>


                <!-- Total Trekkers -->
                <div class="dashboard-card">

                    <div class="card-icon">
                        🥾
                    </div>

                    <div>
                        <h3>
                            {{ adminStore.totalTrekkers }}
                        </h3>

                        <p>
                            Total Trekkers
                        </p>
                    </div>

                </div>


                <!-- Total Staff -->
                <div class="dashboard-card">

                    <div class="card-icon">
                        👨‍💼
                    </div>

                    <div>
                        <h3>
                            {{ adminStore.totalStaff }}
                        </h3>

                        <p>
                            Total Staff
                        </p>
                    </div>

                </div>


                <!-- Total Treks -->
                <div class="dashboard-card">

                    <div class="card-icon">
                        🏔️
                    </div>

                    <div>
                        <h3>
                            {{ adminStore.totalTreks }}
                        </h3>

                        <p>
                            Total Treks
                        </p>
                    </div>

                </div>


            </div>

        </div>

    </div>

</div>

</template>


<style scoped>

* {
    box-sizing: border-box;
}

.dashboard {
    min-height: 100vh;
    width: 100%;
    background: #f5f7fb;
}

.body {
    display: flex;
    width: calc(100% - 250px);
    margin-left: 250px;
    margin-top: 70px;
    min-width: 0;
}

.content {
    flex: 1;
    min-width: 0;
    width: 100%;
    padding: 30px;
    background: #f5f7fb;
    overflow-x: hidden;
}

/* Header */

.dashboard-header {
    margin-bottom: 25px;
}

.dashboard-header h1 {
    font-size: 32px;
    margin-bottom: 8px;
    color: #1f2937;
}

.dashboard-header p {
    font-size: 17px;
    color: #64748b;
}

/* Loading */

.loading {
    padding: 20px;
    color: #067238;
}

/* Error */

.error {
    padding: 20px;
    background: #ffe0e0;
    color: #dc2626;
    border-radius: 12px;
    margin-bottom: 20px;
}

/* Cards */

.dashboard-cards {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 25px;
    width: 100%;
}

/* Individual Card */

.dashboard-card {
    background: white;
    border-radius: 18px;
    padding: 25px;
    display: flex;
    align-items: center;
    gap: 20px;
    min-width: 0;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.06);
}

/* Icon */

.card-icon {
    width: 65px;
    height: 65px;
    border-radius: 15px;
    background: #e8f5ee;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    flex-shrink: 0;
}

.dashboard-card h3 {
    margin: 0;
    font-size: 30px;
    color: #111827;
}

.dashboard-card p {
    margin: 5px 0 0;
    color: #64748b;
    font-size: 16px;
}

/* Smaller screens */

@media (max-width: 1100px) {
    .dashboard-cards {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 700px) {
    .dashboard-cards {
        grid-template-columns: 1fr;
    }

    .content {
        padding: 20px;
    }
}

</style>