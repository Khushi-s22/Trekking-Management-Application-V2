<script setup>

import { onMounted } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { useRouter } from "vue-router";
import { useStaffStore } from "@/stores/staff";


const router = useRouter();

const staffStore = useStaffStore();


// ================= FETCH MY TREKS =================

onMounted(async () => {

    await staffStore.fetchMyTreks();

});


// ================= VIEW DETAILS =================

const viewDetails = (trekId) => {
    router.push(`/staff/trek/${trekId}`);
};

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
                            My Treks
                        </h1>

                        <p>
                            View and manage your assigned treks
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

                    Loading your treks...

                </div>



                <!-- ================= NO TREKS ================= -->

                <div
                    v-else-if="
                        staffStore.treks.length === 0
                    "
                    class="empty-message"
                >

                    <div class="empty-icon">
                        🏔️
                    </div>

                    <h2>
                        No Treks Assigned
                    </h2>

                    <p>
                        You don't have any treks assigned to you yet.
                    </p>

                </div>



                <!-- ================= TREKS ================= -->

                <div
                    v-else
                    class="trek-grid"
                >


                    <!-- ================= TREK CARD ================= -->

                    <div
                        v-for="trek in staffStore.treks"
                        :key="trek.trek_id"
                        class="trek-card"
                    >


                        <!-- CARD HEADER -->

                        <div class="trek-card-header">

                            <div>

                                <h2>
                                    {{ trek.trek_name }}
                                </h2>

                                <p class="location">
                                    📍 {{ trek.location }}
                                </p>

                            </div>


                            <!-- TREK STATUS -->

                            <span
                                v-if="
                                    trek.trek_status ===
                                    'upcoming'
                                "
                                class="status-badge upcoming"
                            >
                                Upcoming
                            </span>


                            <span
                                v-else-if="
                                    trek.trek_status ===
                                    'ongoing'
                                "
                                class="status-badge ongoing"
                            >
                                Ongoing
                            </span>


                            <span
                                v-else-if="
                                    trek.trek_status ===
                                    'completed'
                                "
                                class="status-badge completed"
                            >
                                Completed
                            </span>


                            <span
                                v-else
                                class="status-badge"
                            >
                                {{ trek.trek_status }}
                            </span>

                        </div>



                        <!-- TREK DETAILS -->

                        <div class="trek-details">


                            <div class="detail-item">

                                <span class="detail-label">
                                    Difficulty
                                </span>

                                <span class="detail-value">
                                    {{ trek.difficulty }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Duration
                                </span>

                                <span class="detail-value">
                                    {{ trek.duration }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Available Slots
                                </span>

                                <span class="detail-value">
                                    {{ trek.available_slots }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Start Date
                                </span>

                                <span class="detail-value">
                                    {{ trek.start_date }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    End Date
                                </span>

                                <span class="detail-value">
                                    {{ trek.end_date }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Status
                                </span>

                                <span class="detail-value">
                                    {{ trek.status }}
                                </span>

                            </div>


                        </div>



                        <!-- CARD ACTION -->

                        <div class="trek-actions">

                            <button
                                type="button"
                                class="btn btn-success"
                                @click="viewDetails(trek.trek_id)"
                            >
                                    View Details ->
                            </button>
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
}


.loading-message {
    min-height: 250px;
    display: flex;
    align-items: center;
    justify-content: center;

    color: #6b7280;
    font-size: 17px;
}


.empty-message {
    background: white;
    border-radius: 18px;
    padding: 60px 30px;
    text-align: center;

    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.05);
}

.empty-icon {
    font-size: 50px;
    margin-bottom: 15px;
}

.empty-message h2 {
    margin: 0 0 8px;
    color: #123d27;
}

.empty-message p {
    margin: 0;
    color: #6b7280;
}


.trek-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 25px;
}


.trek-card {
    background: white;
    border-radius: 18px;
    padding: 25px;

    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}

.trek-card:hover {
    transform: translateY(-4px);

    box-shadow:
        0 10px 28px rgba(0, 0, 0, 0.10);
}


.trek-card-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;

    gap: 15px;

    padding-bottom: 20px;

    border-bottom: 1px solid #e5e7eb;
}

.trek-card-header h2 {
    margin: 0;

    font-size: 22px;
    font-weight: 600;

    color: #123d27;
}

.location {
    margin: 7px 0 0;

    font-size: 14px;

    color: #6b7280;
}


.status-badge {
    padding: 7px 13px;

    border-radius: 20px;

    font-size: 12px;
    font-weight: 600;

    white-space: nowrap;
}


/* UPCOMING */

.status-badge.upcoming {
    background: #fff7ed;
    color: #c2410c;
}


/* ONGOING */

.status-badge.ongoing {
    background: #e0f2fe;
    color: #0369a1;
}


/* COMPLETED */

.status-badge.completed {
    background: #dcfce7;
    color: #15803d;
}



.trek-details {
    display: grid;

    grid-template-columns: repeat(2, 1fr);

    gap: 18px;

    padding: 22px 0;
}


.detail-item {
    display: flex;
    flex-direction: column;

    gap: 5px;
}


.detail-label {
    font-size: 12px;

    color: #9ca3af;

    font-weight: 500;
}


.detail-value {
    font-size: 14px;

    color: #374151;

    font-weight: 500;
}

.trek-actions {
    padding-top: 18px;

    border-top: 1px solid #e5e7eb;
}


.details-btn {
    width: 100%;

    padding: 12px 18px;

    border: none;
    border-radius: 10px;

    background: #075f2f;
    color: white;

    font-size: 14px;
    font-weight: 600;

    cursor: pointer;

    transition:
        background 0.2s ease,
        transform 0.2s ease;
}


.details-btn:hover {
    background: #064d27;

    transform: translateY(-1px);
}


@media (max-width: 1100px) {

    .trek-grid {
        grid-template-columns: 1fr;
    }

}


@media (max-width: 900px) {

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

    .page-header h1 {
        font-size: 30px;
    }

    .trek-details {
        grid-template-columns: 1fr;
    }

    .trek-card-header {
        flex-direction: column;
    }

}

</style>