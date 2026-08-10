<script setup>

import { ref, onMounted } from "vue"
import { useRoute, useRouter } from "vue-router"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

import { apiRequest } from "@/services/api"


const route = useRoute()
const router = useRouter()


const trek = ref(null)

const loading = ref(false)
const error = ref("")


/* ================= FETCH TREK ================= */

const fetchTrekDetails = async () => {

    try {

        loading.value = true
        error.value = ""

        const trekId = route.params.trek_id

        const response = await apiRequest(
            `/api/treks/${trekId}`,
            "GET",
            null,
            false
        )

        console.log(
            "Trek Details Response:",
            response
        )

        trek.value = response.trek || null

    } catch (err) {

        console.error(
            "Trek Details Error:",
            err
        )

        error.value =
            err.message ||
            "Failed to load trek details"

    } finally {

        loading.value = false

    }

}


/* ================= BOOK TREK ================= */

const bookTrek = () => {

    if (!trek.value) {
        return
    }

    router.push({
        path: "/trekker/book-trek",
        query: {
            trek_id: trek.value.trek_id
        }
    })

}


/* ================= ON MOUNT ================= */

onMounted(() => {

    fetchTrekDetails()

})

</script>

<template>

    <div class="trek-details-page">

        <!-- ================= NAVBAR ================= -->

        <Navbar />


        <div class="body">

            <!-- ================= SIDEBAR ================= -->

            <Sidebar />


            <!-- ================= MAIN CONTENT ================= -->

            <main class="trek-details-content">

                <!-- LOADING -->

                <div
                    v-if="loading"
                    class="loading-message"
                >

                    Loading trek details...

                </div>


                <!-- ERROR -->

                <div
                    v-else-if="error"
                    class="error-message"
                >

                    {{ error }}

                </div>


                <!-- TREK DETAILS -->

                <div
                    v-else-if="trek"
                    class="trek-details-container"
                >

                    <!-- ================= BACK ================= -->

                    <button
                        class="back-btn"
                        @click="router.back()"
                    >

                        ← Back to Treks

                    </button>


                    <!-- ================= HERO ================= -->

                    <div class="trek-hero">

                        <div class="trek-hero-image">

                            🏔️

                        </div>


                        <div class="trek-hero-content">

                            <span class="difficulty-badge">

                                {{ trek.difficulty }}

                            </span>


                            <h1>
                                {{ trek.trek_name }}
                            </h1>


                            <p class="location">

                                📍 {{ trek.location }}

                            </p>


                            <p class="description">

                                {{ trek.description }}

                            </p>

                        </div>

                    </div>


                    <!-- ================= INFORMATION ================= -->

                    <div class="trek-info-grid">


                        <div class="info-card">

                            <span class="info-icon">
                                ⏱️
                            </span>

                            <div>

                                <small>
                                    Duration
                                </small>

                                <strong>
                                    {{ trek.duration }}
                                </strong>

                            </div>

                        </div>


                        <div class="info-card">

                            <span class="info-icon">
                                📅
                            </span>

                            <div>

                                <small>
                                    Start Date
                                </small>

                                <strong>
                                    {{ trek.start_date }}
                                </strong>

                            </div>

                        </div>


                        <div class="info-card">

                            <span class="info-icon">
                                🏁
                            </span>

                            <div>

                                <small>
                                    End Date
                                </small>

                                <strong>
                                    {{ trek.end_date }}
                                </strong>

                            </div>

                        </div>


                        <div class="info-card">

                            <span class="info-icon">
                                👥
                            </span>

                            <div>

                                <small>
                                    Available Slots
                                </small>

                                <strong>
                                    {{ trek.available_slots }}
                                </strong>

                            </div>

                        </div>


                    </div>


                    <!-- ================= BOOKING ================= -->

                    <div class="booking-section">

                        <div>

                            <p class="price-label">
                                Trek Price
                            </p>

                            <h2>
                                ₹{{ trek.price }}
                            </h2>

                            <span>
                                per person
                            </span>

                        </div>


                        <button
                            class="book-btn"
                            @click="bookTrek"
                            :disabled="!trek.available_slots"
                        >

                            {{
                                trek.available_slots
                                ? "Book This Trek"
                                : "No Slots Available"
                            }}

                        </button>

                    </div>


                </div>


                <!-- NO TREK -->

                <div
                    v-else
                    class="empty-message"
                >

                    Trek information not available.

                </div>

            </main>

        </div>

    </div>

</template>

<style scoped>

.trek-details-page {
    min-height: 100vh;
    background: #f5f7fb;
}


.body {
    display: flex;
}


.trek-details-content {
    flex: 1;

    margin-left: 250px;
    padding: 30px;

    min-height: calc(100vh - 70px);

    box-sizing: border-box;
}


.back-btn {
    border: none;
    background: transparent;

    color: #4f46e5;

    font-size: 14px;
    font-weight: 600;

    cursor: pointer;

    margin-bottom: 20px;
}

.back-btn:hover {
    color: #3730a3;
}



.trek-hero {
    display: grid;

    grid-template-columns: 42% 58%;

    background: white;

    border-radius: 20px;

    overflow: hidden;

    box-shadow:
        0 8px 25px rgba(0, 0, 0, 0.06);

    margin-bottom: 25px;
}


.trek-hero-image {
    min-height: 330px;

    display: flex;

    align-items: center;
    justify-content: center;

    font-size: 100px;

    background:
        linear-gradient(
            135deg,
            #dbeafe,
            #dcfce7
        );
}


.trek-hero-content {
    padding: 40px;
}

.trek-hero-content h1 {
    margin: 15px 0 10px;

    font-size: 36px;

    color: #1f2937;
}

.location {
    color: #6b7280;

    font-size: 16px;

    margin-bottom: 20px;
}

.description {
    color: #6b7280;

    line-height: 1.7;

    font-size: 15px;
}

.difficulty-badge {
    display: inline-block;

    padding: 7px 12px;

    border-radius: 20px;

    background: #ede9fe;

    color: #6d28d9;

    font-size: 12px;

    font-weight: 700;

    text-transform: capitalize;
}


.trek-info-grid {
    display: grid;

    grid-template-columns:
        repeat(4, 1fr);

    gap: 18px;

    margin-bottom: 25px;
}


.info-card {
    background: white;

    border-radius: 15px;

    padding: 20px;

    display: flex;

    align-items: center;

    gap: 14px;

    box-shadow:
        0 5px 18px rgba(0, 0, 0, 0.05);
}

.info-icon {
    width: 45px;
    height: 45px;

    display: flex;

    align-items: center;
    justify-content: center;

    border-radius: 12px;

    background: #eef2ff;

    font-size: 21px;
}

.info-card small {
    display: block;

    color: #9ca3af;

    font-size: 12px;

    margin-bottom: 5px;
}

.info-card strong {
    display: block;

    color: #1f2937;

    font-size: 14px;
}


.booking-section {
    background: white;

    border-radius: 18px;

    padding: 25px 30px;

    display: flex;

    justify-content: space-between;

    align-items: center;

    box-shadow:
        0 6px 20px rgba(0, 0, 0, 0.06);
}

.price-label {
    margin: 0 0 5px;

    color: #6b7280;

    font-size: 13px;
}

.booking-section h2 {
    margin: 0;

    color: #111827;

    font-size: 30px;
}

.booking-section span {
    color: #9ca3af;

    font-size: 13px;
}


.book-btn {
    border: none;

    background: #4f46e5;

    color: white;

    padding: 14px 28px;

    border-radius: 11px;

    font-size: 15px;

    font-weight: 700;

    cursor: pointer;

    transition: 0.2s ease;
}

.book-btn:hover {
    background: #4338ca;

    transform: translateY(-2px);
}

.book-btn:disabled {
    background: #9ca3af;

    cursor: not-allowed;

    transform: none;
}


.loading-message {
    padding: 50px;

    text-align: center;

    color: #6b7280;

    font-size: 16px;
}


.error-message {
    padding: 15px 20px;

    background: #fee2e2;

    color: #b91c1c;

    border-radius: 10px;

    margin-bottom: 20px;
}



.empty-message {
    background: white;

    padding: 50px;

    text-align: center;

    border-radius: 15px;

    color: #6b7280;
}


@media (max-width: 1100px) {

    .trek-details-content {
        margin-left: 220px;
    }

    .trek-info-grid {
        grid-template-columns:
            repeat(2, 1fr);
    }

}


@media (max-width: 800px) {

    .trek-details-content {
        margin-left: 0;

        padding: 20px;
    }

    .trek-hero {
        grid-template-columns: 1fr;
    }

    .trek-hero-image {
        min-height: 220px;
    }

    .booking-section {
        flex-direction: column;

        align-items: flex-start;

        gap: 20px;
    }

    .book-btn {
        width: 100%;
    }

}


@media (max-width: 550px) {

    .trek-info-grid {
        grid-template-columns: 1fr;
    }

    .trek-hero-content {
        padding: 25px;
    }

    .trek-hero-content h1 {
        font-size: 28px;
    }

}
</style>