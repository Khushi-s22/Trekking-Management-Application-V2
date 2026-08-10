<script setup>

import { onMounted } from "vue"
import { useStaffStore } from "@/stores/staff"
import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

const staffStore = useStaffStore()


// ================= FETCH TREK HISTORY =================

onMounted(async () => {

    try {

        await staffStore.fetchStaffTrekHistory()

    } catch (error) {

        console.error(
            "Trek History Error:",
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
                        Trek History
                    </h1>

                    <p>
                        View your completed trek history and trekker feedback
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

                Loading trek history...

            </div>



            <!-- ================= HISTORY ================= -->

            <div
                v-else-if="staffStore.history.length > 0"
                class="history-container"
            >


                <!-- HISTORY CARD -->

                <div
                    v-for="item in staffStore.history"
                    :key="item.history_id"
                    class="history-card"
                >


                    <!-- CARD HEADER -->

                    <div class="history-header">

                        <div>

                            <h2>
                                {{ item.trek_name }}
                            </h2>

                            <span class="history-id">
                                History #{{ item.history_id }}
                            </span>

                        </div>


                        <div class="completed-badge">
                            Completed
                        </div>

                    </div>



                    <!-- DETAILS -->

                    <div class="history-details">


                        <!-- TREK ID -->

                        <div class="history-field">

                            <span class="field-label">
                                Trek ID
                            </span>

                            <span class="field-value">
                                {{ item.trek_id }}
                            </span>

                        </div>



                        <!-- TREKKER ID -->

                        <div class="history-field">

                            <span class="field-label">
                                Trekker ID
                            </span>

                            <span class="field-value">
                                {{ item.trekker_id }}
                            </span>

                        </div>



                        <!-- COMPLETED DATE -->

                        <div class="history-field">

                            <span class="field-label">
                                Completed On
                            </span>

                            <span class="field-value">
                                {{ item.completed_on || "Not provided" }}
                            </span>

                        </div>



                        <!-- FEEDBACK -->

                        <div class="history-field feedback-field">

                            <span class="field-label">
                                Trekker Feedback
                            </span>

                            <p class="feedback">

                                {{
                                    item.feedback ||
                                    "No feedback provided"
                                }}

                            </p>

                        </div>


                    </div>


                </div>


            </div>



            <!-- ================= EMPTY ================= -->

            <div
                v-else
                class="empty-message"
            >

                <div class="empty-icon">
                    🥾
                </div>

                <h2>
                    No Trek History Yet
                </h2>

                <p>
                    Your completed trek history will appear here.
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
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 30px;
    font-weight: 700;
    color: #1f2937;
}

.page-header p {
    margin-top: 8px;
    margin-bottom: 0;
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
    padding: 40px;
    text-align: center;
    color: #6b7280;
    font-size: 16px;
}



.history-container {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 22px;
}



.history-card {
    background: white;
    border-radius: 16px;
    padding: 24px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.06);
    transition: 0.25s ease;
}

.history-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 25px rgba(0, 0, 0, 0.09);
}



.history-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 15px;
    padding-bottom: 18px;
    border-bottom: 1px solid #eef0f3;
}

.history-header h2 {
    margin: 0 0 6px;
    font-size: 21px;
    color: #1f2937;
}

.history-id {
    color: #9ca3af;
    font-size: 13px;
}


.completed-badge {
    background: #dcfce7;
    color: #15803d;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    white-space: nowrap;
}


.history-details {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
    margin-top: 20px;
}

.history-field {
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.field-label {
    font-size: 12px;
    font-weight: 600;
    color: #9ca3af;
    text-transform: uppercase;
    letter-spacing: 0.4px;
}

.field-value {
    font-size: 14px;
    color: #374151;
    word-break: break-word;
}



.history-field:last-child {
    grid-column: 1 / -1;
}

.feedback {
    margin: 0;
    padding: 13px 15px;
    background: #f8fafc;
    border-left: 4px solid #6366f1;
    border-radius: 7px;
    color: #4b5563;
    line-height: 1.6;
    font-size: 14px;
}


.empty-message {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 16px;
    padding: 60px 30px;
    text-align: center;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.05);
}

.empty-icon {
    font-size: 45px;
    margin-bottom: 12px;
}

.empty-message h2 {
    margin: 0 0 8px;
    color: #374151;
    font-size: 22px;
}

.empty-message p {
    margin: 0;
    color: #9ca3af;
    font-size: 14px;
}


@media (max-width: 900px) {

    .history-container {
        grid-template-columns: 1fr;
    }

}


@media (max-width: 700px) {

    .staff-content {
        margin-left: 0;
        padding: 90px 20px 30px;
    }

    .page-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 15px;
    }

    .history-details {
        grid-template-columns: 1fr;
    }

    .history-field:last-child {
        grid-column: auto;
    }

}


@media (max-width: 500px) {

    .history-card {
        padding: 18px;
    }

    .history-header {
        flex-direction: column;
    }

    .page-header h1 {
        font-size: 25px;
    }

}
</style>