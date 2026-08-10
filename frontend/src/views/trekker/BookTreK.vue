<script setup>

import { ref, computed, onMounted } from "vue"

import { useRoute, useRouter } from "vue-router"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

import { apiRequest } from "@/services/api"


const route = useRoute()
const router = useRouter()


const trek = ref(null)

const totalPeople = ref(1)

const loading = ref(false)

const bookingLoading = ref(false)

const error = ref("")

const bookingError = ref("")


/* ================= FETCH TREK ================= */

const fetchTrek = async () => {

    try {

        loading.value = true
        error.value = ""

        const trekId = route.query.trek_id

        const response = await apiRequest(
            `/api/treks/${trekId}`,
            "GET",
            null,
            false
        )

        console.log(
            "Booking Trek Response:",
            response
        )

        trek.value = response.trek || null

    } catch (err) {

        console.error(
            "Booking Trek Error:",
            err
        )

        error.value =
            err.message ||
            "Failed to load trek"

    } finally {

        loading.value = false

    }

}


/* ================= TOTAL AMOUNT ================= */

const totalAmount = computed(() => {

    if (!trek.value) {
        return 0
    }

    return trek.value.price * totalPeople.value

})


/* ================= CONFIRM BOOKING ================= */

const confirmBooking = async () => {

    bookingError.value = ""

    if (!totalPeople.value || totalPeople.value < 1) {

        bookingError.value =
            "Please enter number of people"

        return

    }


    if (
        totalPeople.value >
        trek.value.available_slots
    ) {

        bookingError.value =
            "Not enough slots available"

        return

    }


    try {

        bookingLoading.value = true

        const response = await apiRequest(
            "/api/trekker/book-trek",
            "POST",
            {
                trek_id: trek.value.trek_id,
                total_people: totalPeople.value
            },
            true
        )

        console.log(
            "Booking Response:",
            response
        )


        alert(
            response.message ||
            "Trek booked successfully"
        )


        router.push("/trekker/bookings")


    } catch (err) {

        console.error(
            "Booking Error:",
            err
        )

        bookingError.value =
            err.message ||
            "Booking failed"

    } finally {

        bookingLoading.value = false

    }

}


/* ================= ON MOUNT ================= */

onMounted(() => {

    fetchTrek()

})

</script>

<template>

    <div class="book-trek-page">

        <Navbar />

        <div class="body">

            <Sidebar />

            <main class="book-trek-content">

                <button
                    class="back-btn"
                    @click="router.back()"
                >
                    ← Back
                </button>


                <div
                    v-if="loading"
                    class="loading-message"
                >
                    Loading trek details...
                </div>


                <div
                    v-else-if="error"
                    class="error-message"
                >
                    {{ error }}
                </div>


                <div
                    v-else-if="trek"
                    class="booking-container"
                >

                    <div class="page-header">

                        <h1>
                            Book Your Trek
                        </h1>

                        <p>
                            Complete your booking for
                            {{ trek.trek_name }}
                        </p>

                    </div>


                    <!-- TREK SUMMARY -->

                    <div class="trek-summary">

                        <h2>
                            {{ trek.trek_name }}
                        </h2>

                        <p>
                            📍 {{ trek.location }}
                        </p>

                        <p>
                            ⏱️ {{ trek.duration }}
                        </p>

                        <p>
                            💰 ₹{{ trek.price }} per person
                        </p>

                        <p>
                            👥 {{ trek.available_slots }}
                            slots available
                        </p>

                    </div>


                    <!-- BOOKING FORM -->

                    <div class="booking-card">

                        <h2>
                            Booking Details
                        </h2>


                        <div class="form-group">

                            <label>
                                Number of People
                            </label>

                            <input
                                v-model.number="totalPeople"
                                type="number"
                                min="1"
                                :max="trek.available_slots"
                            />

                        </div>


                        <div class="total-section">

                            <span>
                                Total Amount
                            </span>

                            <strong>
                                ₹{{ totalAmount }}
                            </strong>

                        </div>


                        <div
                            v-if="bookingError"
                            class="error-message"
                        >
                            {{ bookingError }}
                        </div>


                        <button
                            class="confirm-btn"
                            @click="confirmBooking"
                            :disabled="bookingLoading"
                        >

                            {{
                                bookingLoading
                                ? "Booking..."
                                : "Confirm Booking"
                            }}

                        </button>

                    </div>

                </div>


                <div
                    v-else
                    class="empty-message"
                >

                    Trek not found.

                </div>

            </main>

        </div>

    </div>

</template>

<style scoped>

.book-trek-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
}

.book-trek-content {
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

.page-header h1 {
    margin-bottom: 8px;
    color: #1f2937;
}

.page-header p {
    color: #6b7280;
}

.booking-container {
    max-width: 850px;
    margin: auto;
}

.trek-summary {
    background: white;
    padding: 25px;
    border-radius: 16px;
    margin: 25px 0;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.05);
}

.trek-summary h2 {
    margin-top: 0;
    color: #1f2937;
}

.trek-summary p {
    color: #6b7280;
    margin: 8px 0;
}

.booking-card {
    background: white;
    padding: 30px;
    border-radius: 18px;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
}

.booking-card h2 {
    margin-top: 0;
    color: #1f2937;
}

.form-group {
    margin: 25px 0;
}

.form-group label {
    display: block;
    margin-bottom: 8px;
    font-weight: 600;
    color: #374151;
}

.form-group input {
    width: 100%;
    padding: 12px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    box-sizing: border-box;
    font-size: 15px;
}

.total-section {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 0;
    border-top: 1px solid #e5e7eb;
    border-bottom: 1px solid #e5e7eb;
}

.total-section span {
    color: #6b7280;
}

.total-section strong {
    font-size: 25px;
    color: #4f46e5;
}

.confirm-btn {
    width: 100%;
    margin-top: 25px;
    padding: 14px;
    border: none;
    border-radius: 10px;
    background: #4f46e5;
    color: white;
    font-size: 16px;
    font-weight: 700;
    cursor: pointer;
}

.confirm-btn:hover {
    background: #4338ca;
}

.confirm-btn:disabled {
    background: #9ca3af;
    cursor: not-allowed;
}

.loading-message,
.empty-message {
    background: white;
    padding: 40px;
    text-align: center;
    border-radius: 15px;
    color: #6b7280;
}

.error-message {
    padding: 12px 15px;
    margin: 15px 0;
    border-radius: 8px;
    background: #fee2e2;
    color: #b91c1c;
}

@media (max-width: 800px) {

    .book-trek-content {
        margin-left: 0;
        padding: 20px;
    }

}

</style>