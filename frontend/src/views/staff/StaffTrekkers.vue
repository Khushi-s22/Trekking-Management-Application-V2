<script setup>

import { ref, onMounted, watch } from "vue"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

import { useStaffStore } from "@/stores/staff"


const staffStore = useStaffStore()


// ================= SELECTED TREK =================

const selectedTrekId = ref("")


// ================= LOAD ASSIGNED TREKS =================

onMounted(async () => {

    try {

        // Pehle staff ke assigned treks load honge
        await staffStore.fetchMyTreks()

    } catch (error) {

        console.error(
            "My Treks Error:",
            error
        )

    }

})


// ================= LOAD TREKKERS =================

watch(selectedTrekId, async (trekId) => {

    if (!trekId) {

        staffStore.trekkers = []

        return

    }


    try {

        await staffStore.fetchTrekkers(
            trekId
        )

    } catch (error) {

        console.error(
            "Trekkers Error:",
            error
        )

    }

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


                <!-- ================= PAGE HEADER ================= -->

                <div class="page-header">

                    <div>

                        <h1>
                            Trekkers
                        </h1>

                        <p>
                            View trekkers registered for your assigned treks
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

                    Loading trekkers...

                </div>



                <!-- ================= TREKKERS CONTENT ================= -->

                <div
                    v-else
                    class="trekkers-content"
                >


                    <!-- ================= TREK SELECT ================= -->

                    <div class="trek-selector-card">

                        <div>

                            <h2>
                                Select Trek
                            </h2>

                            <p>
                                Choose an assigned trek to view its trekkers.
                            </p>

                        </div>


                        <select
                            v-model="selectedTrekId"
                            class="trek-select"
                        >

                            <option value="">
                                Select a trek
                            </option>

                            <option
                                v-for="trek in staffStore.treks"
                                :key="trek.trek_id"
                                :value="trek.trek_id"
                            >

                                {{ trek.trek_name }}

                            </option>

                        </select>

                    </div>



                    <!-- ================= NO TREK SELECTED ================= -->

                    <div
                        v-if="!selectedTrekId"
                        class="empty-card"
                    >

                        <div class="empty-icon">
                            👥
                        </div>

                        <h3>
                            Select a Trek
                        </h3>

                        <p>
                            Select one of your assigned treks
                            to view the registered trekkers.
                        </p>

                    </div>



                    <!-- ================= TREKKERS LIST ================= -->

                    <div
                        v-else
                        class="trekkers-card"
                    >

                        <div class="card-header">

                            <div>

                                <h2>
                                    Trekker List
                                </h2>

                                <p>
                                    Trekkers registered for this trek
                                </p>

                            </div>


                            <div class="trekker-count">

                                {{ staffStore.trekkers.length }}

                                <span>
                                    Trekkers
                                </span>

                            </div>

                        </div>



                        <!-- ================= NO TREKKERS ================= -->

                        <div
                            v-if="staffStore.trekkers.length === 0"
                            class="empty-card small"
                        >

                            <div class="empty-icon">
                                👤
                            </div>

                            <h3>
                                No Trekkers Found
                            </h3>

                            <p>
                                There are no trekkers registered
                                for this trek yet.
                            </p>

                        </div>



                        <!-- ================= TREKKER TABLE ================= -->

                        <div
                            v-else
                            class="table-container"
                        >

                            <table class="trekker-table">

                                <thead>

                                    <tr>

                                        <th>
                                            #
                                        </th>

                                        <th>
                                            Name
                                        </th>

                                        <th>
                                            Email
                                        </th>

                                        <th>
                                            Phone
                                        </th>

                                        <th>
                                            Booking Status
                                        </th>

                                    </tr>

                                </thead>


                                <tbody>

                                    <tr
                                        v-for="(trekker, index) in staffStore.trekkers"
                                        :key="trekker.trekker_id"
                                    >

                                        <td>
                                            {{ index + 1 }}
                                        </td>

                                        <td>

                                            <div class="trekker-name">

                                                <div class="trekker-avatar">
                                                    👤
                                                </div>

                                                <strong>
                                                    {{ trekker.name }}
                                                </strong>

                                            </div>

                                        </td>

                                        <td>
                                            {{ trekker.email }}
                                        </td>

                                        <td>
                                            {{ trekker.phone || "N/A" }}
                                        </td>

                                        <td>

                                            <span
                                                class="status-badge"
                                                :class="trekker.booking_status"
                                            >

                                                {{ trekker.booking_status }}

                                            </span>

                                        </td>

                                    </tr>

                                </tbody>

                            </table>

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
    background: #f5f7fb;
    padding-top: 70px;
}

.body {
    display: flex;
    min-height: calc(100vh - 70px);
}

.staff-content {
    flex: 1;
    margin-left: 250px;
    padding: 40px 50px;
    width: calc(100% - 250px);
    box-sizing: border-box;
}

.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0 0 8px;
    font-size: 34px;
    font-weight: 700;
    color: #123d2a;
}

.page-header p {
    margin: 0;
    color: #6b7280;
    font-size: 16px;
}



.trek-selector-card {
    background: white;
    padding: 25px 30px;
    border-radius: 18px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 25px;
    margin-bottom: 25px;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.06);
}

.trek-selector-card h2 {
    margin: 0 0 6px;
    color: #17202a;
    font-size: 22px;
}

.trek-selector-card p {
    margin: 0;
    color: #6b7280;
}

.trek-select {
    width: 280px;
    padding: 12px 15px;
    border: 1px solid #d1d5db;
    border-radius: 10px;
    background: white;
    font-size: 15px;
    outline: none;
    cursor: pointer;
}

.trek-select:focus {
    border-color: #123d2a;
}


.trekkers-card {
    background: white;
    border-radius: 18px;
    padding: 30px;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.06);
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.card-header h2 {
    margin: 0 0 6px;
    font-size: 24px;
    color: #17202a;
}

.card-header p {
    margin: 0;
    color: #6b7280;
}



.trekker-count {
    background: #e8f5ee;
    color: #123d2a;
    padding: 10px 16px;
    border-radius: 12px;
    font-size: 20px;
    font-weight: 700;
}

.trekker-count span {
    font-size: 13px;
    font-weight: 500;
    margin-left: 4px;
}


.table-container {
    width: 100%;
    overflow-x: auto;
}

.trekker-table {
    width: 100%;
    border-collapse: collapse;
}

.trekker-table th {
    text-align: left;
    padding: 15px;
    background: #f8faf9;
    color: #4b5563;
    font-size: 14px;
    font-weight: 600;
    border-bottom: 1px solid #e5e7eb;
}

.trekker-table td {
    padding: 17px 15px;
    border-bottom: 1px solid #eef0f2;
    color: #374151;
    font-size: 14px;
}

.trekker-table tbody tr:hover {
    background: #fafcfb;
}


.trekker-name {
    display: flex;
    align-items: center;
    gap: 10px;
}

.trekker-avatar {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: #e8f5ee;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
}


.status-badge {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    text-transform: capitalize;
}

.status-badge.confirmed {
    background: #dcfce7;
    color: #166534;
}

.status-badge.pending {
    background: #fef3c7;
    color: #92400e;
}

.status-badge.cancelled {
    background: #fee2e2;
    color: #991b1b;
}


.empty-card {
    background: white;
    border-radius: 18px;
    padding: 60px 30px;
    text-align: center;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.06);
    margin-bottom: 25px;
}

.empty-card.small {
    box-shadow: none;
    padding: 50px 20px;
}

.empty-icon {
    font-size: 50px;
    margin-bottom: 15px;
}

.empty-card h3 {
    margin: 0 0 8px;
    color: #374151;
}

.empty-card p {
    margin: 0;
    color: #6b7280;
}



.loading-message {
    background: white;
    padding: 50px;
    text-align: center;
    border-radius: 18px;
    color: #166534;
}


.error-message {
    background: #fee2e2;
    color: #991b1b;
    padding: 15px 20px;
    border-radius: 12px;
    margin-bottom: 20px;
}



@media (max-width: 900px) {

    .staff-content {
        padding: 25px;
    }

    .trek-selector-card {
        flex-direction: column;
        align-items: stretch;
    }

    .trek-select {
        width: 100%;
    }

}

@media (max-width: 600px) {

    .staff-content {
        padding: 18px;
    }

    .trekkers-card {
        padding: 18px;
    }

    .page-header h1 {
        font-size: 28px;
    }

}
</style>