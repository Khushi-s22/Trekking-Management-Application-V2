<script setup>

import { ref, onMounted } from "vue"
import { apiRequest } from "@/services/api"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"


const history = ref([])

const loading = ref(false)
const error = ref("")


// ================= FETCH TREK HISTORY =================

const fetchHistory = async () => {

    try {

        loading.value = true
        error.value = ""

        const response = await apiRequest(
            "/api/trekker/history",
            "GET",
            null,
            true
        )

        console.log(
            "Trek History Response:",
            response
        )

        history.value =
            response.history || []

    } catch (err) {

        console.error(
            "Trek History Error:",
            err
        )

        error.value =
            err.message ||
            "Failed to load trek history"

    } finally {

        loading.value = false

    }

}


// ================= LOAD =================

onMounted(() => {

    fetchHistory()

})

</script>


<template>

<div class="history-page">

    <Navbar />

    <div class="body">

        <Sidebar />


        <main class="history-content">

            <!-- HEADER -->

            <div class="page-header">

                <div>

                    <h1>
                        Trek History
                    </h1>

                    <p>
                        View your completed trek adventures
                    </p>

                </div>

            </div>


            <!-- LOADING -->

            <div
                v-if="loading"
                class="loading-message"
            >

                Loading trek history...

            </div>


            <!-- ERROR -->

            <div
                v-else-if="error"
                class="error-message"
            >

                {{ error }}

            </div>


            <!-- EMPTY -->

            <div
                v-else-if="history.length === 0"
                class="empty-message"
            >

                <div class="empty-icon">
                    🏔️
                </div>

                <h2>
                    No Trek History
                </h2>

                <p>
                    Your completed treks will appear here.
                </p>

            </div>


            <!-- HISTORY -->

            <div
                v-else
                class="history-grid"
            >

                <div
                    v-for="item in history"
                    :key="item.history_id"
                    class="history-card"
                >

                    <!-- ICON -->

                    <div class="history-icon">
                        🏔️
                    </div>


                    <!-- TREK -->

                    <div class="history-details">

                        <h2>
                            {{ item.trek_name }}
                        </h2>

                        <p class="location">
                            📍 {{ item.location }}
                        </p>


                        <div class="history-info">

                            <div>

                                <span>
                                    Completed On
                                </span>

                                <strong>
                                    {{ item.completed_on }}
                                </strong>

                            </div>


                            <div>

                                <span>
                                    Staff
                                </span>

                                <strong>
                                    {{ item.staff_name || "N/A" }}
                                </strong>

                            </div>

                        </div>


                        <!-- FEEDBACK -->

                        <div
                            v-if="item.feedback"
                            class="feedback"
                        >

                            <span>
                                💬 Feedback
                            </span>

                            <p>
                                {{ item.feedback }}
                            </p>

                        </div>

                    </div>

                </div>

            </div>

        </main>

    </div>

</div>

</template>

<style scoped>

.history-page {
    min-height: 100vh;
    background: #f5f7fb;
}



.body {
    display: flex;
    min-height: calc(100vh - 80px);
    padding-top: 0;
}


.history-content {
    flex: 1;
    padding: 35px 45px;
    overflow-y: auto;
    min-height: calc(100vh - 80px);
    box-sizing: border-box;
    margin-left: 320px;
    margin-top: 80px;
}


.page-header {
    margin-bottom: 30px;
}


.page-header h1 {
    margin: 0;
    font-size: 32px;
    color: #123d2a;
}


.page-header p {
    margin-top: 8px;
    color: #718096;
    font-size: 16px;
}

.history-grid {
    display: grid;
    grid-template-columns: repeat(
        auto-fit,
        minmax(350px, 1fr)
    );
    gap: 25px;
}



.history-card {
    background: white;
    border-radius: 18px;
    padding: 25px;
    display: flex;
    gap: 20px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
    transition: 0.25s ease;
}


.history-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
}


.history-icon {
    min-width: 65px;
    height: 65px;
    border-radius: 15px;
    background: #e8f5ee;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 32px;
}


.history-details {
    flex: 1;
}


.history-details h2 {
    margin: 0;
    color: #123d2a;
    font-size: 22px;
}


.location {
    margin: 8px 0 20px;
    color: #718096;
}


.history-info {
    display: flex;
    gap: 35px;
    border-top: 1px solid #edf0f2;
    padding-top: 18px;
}


.history-info div {
    display: flex;
    flex-direction: column;
    gap: 6px;
}


.history-info span {
    font-size: 13px;
    color: #8a94a6;
}


.history-info strong {
    color: #263238;
    font-size: 14px;
}

.feedback {
    margin-top: 20px;
    padding: 15px;
    background: #f7f9fc;
    border-radius: 12px;
}


.feedback span {
    font-size: 13px;
    color: #667085;
    font-weight: 600;
}


.feedback p {
    margin: 7px 0 0;
    color: #475467;
    line-height: 1.5;
}

.loading-message {
    text-align: center;
    padding: 60px;
    color: #667085;
    font-size: 18px;
}



.error-message {
    padding: 18px;
    background: #fee4e2;
    color: #b42318;
    border-radius: 12px;
}



.empty-message {
    background: white;
    border-radius: 18px;
    padding: 70px 30px;
    text-align: center;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
}


.empty-icon {
    font-size: 55px;
    margin-bottom: 15px;
}


.empty-message h2 {
    margin: 0;
    color: #123d2a;
}


.empty-message p {
    color: #718096;
    margin-top: 10px;
}


@media (max-width: 768px) {

    .history-content {
        padding: 25px 20px;
    }


    .history-grid {
        grid-template-columns: 1fr;
    }


    .history-card {
        flex-direction: column;
    }


    .history-info {
        flex-direction: column;
        gap: 15px;
    }

}

</style>