<script setup>

import { ref, onMounted } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { useRoute, useRouter } from "vue-router";

import { useStaffStore } from "@/stores/staff";


const route = useRoute();
const router = useRouter();

const staffStore = useStaffStore();


// ================= TREK ID =================

const trekId = route.params.trek_id;


// ================= STATUS =================

const selectedStatus = ref("");

const statusMessage = ref("");

const statusError = ref("");


// ================= FETCH TREK DETAILS =================

const fetchTrekDetails = async () => {

    statusError.value = "";

    try {

        await staffStore.fetchTrekDetails(
            trekId
        );

        if (staffStore.trekDetails) {

            selectedStatus.value =
                staffStore.trekDetails.trek_status;

        }

    } catch (error) {

        console.error(
            "Trek Details Error:",
            error
        );

    }

};


// ================= UPDATE STATUS =================

const updateStatus = async () => {

    statusMessage.value = "";
    statusError.value = "";

    if (!selectedStatus.value) {

        statusError.value =
            "Please select a trek status.";

        return;

    }

    try {

        await staffStore.updateTrekStatus(
            trekId,
            selectedStatus.value
        );

        statusMessage.value =
            "Trek status updated successfully!";

    } catch (error) {

        console.error(
            "Status Update Error:",
            error
        );

        statusError.value =
            error.message;

    }

};


// ================= BACK =================

const goBack = () => {

    router.back();

};


// ================= PAGE LOAD =================

onMounted(async () => {

    await fetchTrekDetails();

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
                            Trek Details
                        </h1>

                        <p>
                            View and manage your assigned trek
                        </p>

                    </div>


                    <button
                        type="button"
                        class="back-btn"
                        @click="goBack"
                    >
                        ← Back
                    </button>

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

                    Loading trek details...

                </div>



                <!-- ================= TREK DETAILS ================= -->

                <div
                    v-else-if="staffStore.trekDetails"
                    class="details-container"
                >


                    <!-- ================= TREK HEADER CARD ================= -->

                    <div class="trek-header-card">

                        <div>

                            <h2>
                                {{ staffStore.trekDetails.trek_name }}
                            </h2>

                            <p class="location">
                                📍
                                {{ staffStore.trekDetails.location }}
                            </p>

                        </div>


                        <!-- STATUS -->

                        <span
                            v-if="
                                staffStore.trekDetails.trek_status ===
                                'upcoming'
                            "
                            class="status-badge upcoming"
                        >
                            Upcoming
                        </span>


                        <span
                            v-else-if="
                                staffStore.trekDetails.trek_status ===
                                'ongoing'
                            "
                            class="status-badge ongoing"
                        >
                            Ongoing
                        </span>


                        <span
                            v-else-if="
                                staffStore.trekDetails.trek_status ===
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
                            {{ staffStore.trekDetails.trek_status }}
                        </span>

                    </div>



                    <!-- ================= DETAILS ================= -->

                    <div class="details-card">

                        <h2>
                            Trek Information
                        </h2>


                        <div class="details-grid">


                            <div class="detail-item">

                                <span class="detail-label">
                                    Trek ID
                                </span>

                                <span class="detail-value">
                                    #{{ staffStore.trekDetails.trek_id }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Difficulty
                                </span>

                                <span class="detail-value">
                                    {{ staffStore.trekDetails.difficulty }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Duration
                                </span>

                                <span class="detail-value">
                                    {{ staffStore.trekDetails.duration }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Available Slots
                                </span>

                                <span class="detail-value">
                                    {{ staffStore.trekDetails.available_slots }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Price
                                </span>

                                <span class="detail-value">
                                    ₹{{ staffStore.trekDetails.price }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Start Date
                                </span>

                                <span class="detail-value">
                                    {{ staffStore.trekDetails.start_date }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    End Date
                                </span>

                                <span class="detail-value">
                                    {{ staffStore.trekDetails.end_date }}
                                </span>

                            </div>


                            <div class="detail-item">

                                <span class="detail-label">
                                    Booking Status
                                </span>

                                <span class="detail-value">
                                    {{ staffStore.trekDetails.status }}
                                </span>

                            </div>


                        </div>


                        <!-- DESCRIPTION -->

                        <div class="description-section">

                            <span class="detail-label">
                                Description
                            </span>

                            <p>
                                {{ staffStore.trekDetails.description }}
                            </p>

                        </div>

                    </div>



                    <!-- ================= UPDATE STATUS ================= -->

                    <div class="status-card">

                        <div class="status-card-header">

                            <div>

                                <h2>
                                    Update Trek Status
                                </h2>

                                <p>
                                    Change the current status of this trek.
                                </p>

                            </div>

                        </div>


                        <!-- SUCCESS -->

                        <div
                            v-if="statusMessage"
                            class="success-message"
                        >

                            {{ statusMessage }}

                        </div>


                        <!-- ERROR -->

                        <div
                            v-if="statusError"
                            class="form-error"
                        >

                            {{ statusError }}

                        </div>


                        <div class="status-form">

                            <div class="form-group">

                                <label>
                                    Trek Status
                                </label>

                                <select
                                    v-model="selectedStatus"
                                >

                                    <option value="">
                                        Select status
                                    </option>

                                    <option value="upcoming">
                                        Upcoming
                                    </option>

                                    <option value="ongoing">
                                        Ongoing
                                    </option>

                                    <option value="completed">
                                        Completed
                                    </option>

                                </select>

                            </div>


                            <button
                                type="button"
                                class="update-status-btn"
                                @click="updateStatus"
                            >
                                Update Status
                            </button>

                        </div>

                    </div>


                </div>



                <!-- ================= NO DATA ================= -->

                <div
                    v-else
                    class="empty-message"
                >

                    <div class="empty-icon">
                        🏔️
                    </div>

                    <h2>
                        Trek Not Found
                    </h2>

                    <p>
                        The trek details could not be loaded.
                    </p>

                </div>


            </main>

        </div>

    </div>

</template>

<style scoped>

.staff-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
    min-height: calc(100vh - 80px);
}



.staff-content {
    flex: 1;
    margin-left: 323px;
    padding: 110px 40px 50px;
    box-sizing: border-box;
}



.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;

    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;

    font-size: 36px;
    font-weight: 600;

    color: #123d27;
}

.page-header p {
    margin: 8px 0 0;

    font-size: 16px;
    color: #6b7280;
}


.back-btn {
    border: none;
    border-radius: 10px;

    padding: 11px 20px;

    background: #ffffff;
    color: #123d27;

    font-size: 14px;
    font-weight: 600;

    cursor: pointer;

    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.06);

    transition: 0.2s ease;
}

.back-btn:hover {
    background: #123d27;
    color: white;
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
    min-height: 300px;

    display: flex;
    align-items: center;
    justify-content: center;

    color: #6b7280;

    font-size: 17px;
}


.details-container {
    display: flex;
    flex-direction: column;

    gap: 25px;
}



.trek-header-card {
    display: flex;
    justify-content: space-between;
    align-items: center;

    padding: 28px 30px;

    background: white;

    border-radius: 18px;

    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
}

.trek-header-card h2 {
    margin: 0;

    font-size: 26px;
    font-weight: 600;

    color: #123d27;
}

.location {
    margin: 8px 0 0;

    color: #6b7280;

    font-size: 15px;
}


.status-badge {
    padding: 8px 16px;

    border-radius: 20px;

    font-size: 13px;
    font-weight: 600;

    white-space: nowrap;
}

.status-badge.upcoming {
    background: #fff7ed;
    color: #c2410c;
}

.status-badge.ongoing {
    background: #e0f2fe;
    color: #0369a1;
}

.status-badge.completed {
    background: #dcfce7;
    color: #15803d;
}


.details-card {
    padding: 30px;

    background: white;

    border-radius: 18px;

    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
}

.details-card h2,
.status-card h2 {
    margin: 0 0 25px;

    font-size: 21px;

    color: #123d27;
}


.details-grid {
    display: grid;

    grid-template-columns: repeat(4, 1fr);

    gap: 25px;

    padding-bottom: 25px;

    border-bottom: 1px solid #e5e7eb;
}

.detail-item {
    display: flex;
    flex-direction: column;

    gap: 6px;
}

.detail-label {
    font-size: 12px;

    color: #9ca3af;

    font-weight: 500;
}

.detail-value {
    font-size: 15px;

    color: #374151;

    font-weight: 600;
}



.description-section {
    padding-top: 25px;
}

.description-section p {
    margin: 8px 0 0;

    line-height: 1.7;

    font-size: 15px;

    color: #4b5563;
}

.status-card {
    padding: 30px;

    background: white;

    border-radius: 18px;

    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
}

.status-card-header p {
    margin: -15px 0 25px;

    color: #6b7280;

    font-size: 14px;
}



.status-form {
    display: flex;
    align-items: flex-end;

    gap: 18px;
}

.form-group {
    flex: 1;

    display: flex;
    flex-direction: column;

    gap: 8px;
}

.form-group label {
    font-size: 13px;

    font-weight: 600;

    color: #374151;
}

.form-group select {
    width: 100%;

    padding: 12px 14px;

    border: 1px solid #d1d5db;

    border-radius: 10px;

    background: white;

    color: #374151;

    font-size: 14px;

    outline: none;

    cursor: pointer;
}

.form-group select:focus {
    border-color: #075f2f;

    box-shadow: 0 0 0 3px rgba(7, 95, 47, 0.1);
}

.update-status-btn {
    padding: 12px 22px;

    border: none;

    border-radius: 10px;

    background: #075f2f;

    color: white;

    font-size: 14px;

    font-weight: 600;

    cursor: pointer;

    transition: 0.2s ease;
}

.update-status-btn:hover {
    background: #064d27;

    transform: translateY(-1px);
}


.success-message {
    padding: 13px 16px;

    margin-bottom: 18px;

    border-radius: 10px;

    background: #dcfce7;

    color: #15803d;

    font-size: 14px;
}



.form-error {
    padding: 13px 16px;

    margin-bottom: 18px;

    border-radius: 10px;

    background: #fee2e2;

    color: #b91c1c;

    font-size: 14px;
}


.empty-message {
    padding: 70px 30px;

    text-align: center;

    background: white;

    border-radius: 18px;

    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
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


@media (max-width: 1100px) {

    .details-grid {
        grid-template-columns: repeat(2, 1fr);
    }

}

@media (max-width: 900px) {

    .staff-content {
        margin-left: 280px;

        padding: 105px 25px 40px;
    }

    .status-form {
        flex-direction: column;
        align-items: stretch;
    }

}

@media (max-width: 700px) {

    .staff-content {
        margin-left: 0;

        padding: 100px 15px 30px;
    }

    .page-header {
        align-items: flex-start;

        gap: 15px;

        flex-direction: column;
    }

    .page-header h1 {
        font-size: 30px;
    }

    .trek-header-card {
        flex-direction: column;

        align-items: flex-start;

        gap: 15px;
    }

    .details-grid {
        grid-template-columns: 1fr;
    }

}
</style>