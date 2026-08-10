<script setup>

import { ref } from "vue"
import { useRoute, useRouter } from "vue-router"
import { useTrekkerStore } from "@/stores/trekker"
import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"


const route = useRoute()
const router = useRouter()

const trekkerStore = useTrekkerStore()

const bookingId = ref(route.query.booking_id || null)

const paymentMethod = ref("UPI")

const loading = ref(false)
const error = ref("")
const success = ref("")

// ================= MAKE PAYMENT =================

const makePayment = async () => {

    if (!bookingId.value) {

        error.value =
            "Booking information not found."

        return
    }

    try {

        loading.value = true
        error.value = ""
        success.value = ""

        const response =
            await trekkerStore.makePayment(
                bookingId.value,
                paymentMethod.value
            )

        console.log(
            "Payment Response:",
            response
        )

        success.value =
            response.message ||
            "Payment successful"

        // Go to payment history after success

        setTimeout(() => {

            router.push(
                "/trekker/payment-history"
            )

        }, 1000)

    } catch (err) {

        console.error(
            "Payment Error:",
            err
        )

        error.value =
            err.message ||
            "Payment failed"

    } finally {

        loading.value = false

    }

}

</script>

<template>

    <div class="payment-page">

        <Navbar />

        <div class="body">

            <Sidebar />

            <main class="payment-content">

                <!-- HEADER -->

                <div class="page-header">

                    <h1>
                        Make Payment
                    </h1>

                    <p>
                        Complete your trek booking payment
                    </p>

                </div>


                <!-- PAYMENT CARD -->

                <div class="payment-card">

                    <div class="payment-icon">
                        💳
                    </div>

                    <h2>
                        Trek Payment
                    </h2>

                    <p class="payment-description">
                        Choose your preferred payment method
                        to complete your booking.
                    </p>


                    <!-- BOOKING ID -->

                    <div class="booking-info">

                        <span>
                            Booking ID
                        </span>

                        <strong>
                            #{{ bookingId }}
                        </strong>

                    </div>


                    <!-- PAYMENT METHOD -->

                    <div class="form-group">

                        <label>
                            Payment Method
                        </label>

                        <select
                            v-model="paymentMethod"
                        >

                            <option value="UPI">
                                UPI
                            </option>

                            <option value="Card">
                                Debit / Credit Card
                            </option>

                            <option value="Net Banking">
                                Net Banking
                            </option>

                        </select>

                    </div>


                    <!-- ERROR -->

                    <div
                        v-if="error"
                        class="error-message"
                    >

                        {{ error }}

                    </div>


                    <!-- SUCCESS -->

                    <div
                        v-if="success"
                        class="success-message"
                    >

                        {{ success }}

                    </div>


                    <!-- PAY BUTTON -->

                    <button
                        class="pay-btn"
                        :disabled="loading"
                        @click="makePayment"
                    >

                        <span v-if="loading">
                            Processing...
                        </span>

                        <span v-else>
                            Pay Now
                        </span>

                    </button>


                    <!-- BACK -->

                    <router-link
                        to="/trekker/bookings"
                        class="back-link"
                    >

                        ← Back to My Bookings

                    </router-link>

                </div>

            </main>

        </div>

    </div>

</template>

<style scoped>

.payment-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
}

.payment-content {
    flex: 1;
    margin-left: 250px;
    padding: 35px;
    min-height: calc(100vh - 70px);
    box-sizing: border-box;
}


.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0 0 8px;
    font-size: 30px;
    color: #1f2937;
}

.page-header p {
    margin: 0;
    color: #6b7280;
}


.payment-card {
    max-width: 550px;
    margin: 30px auto;

    background: white;

    padding: 35px;

    border-radius: 20px;

    box-shadow:
        0 8px 25px rgba(0, 0, 0, 0.07);

    text-align: center;
}

.payment-icon {
    width: 70px;
    height: 70px;

    margin: 0 auto 15px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 50%;

    background: #eef2ff;

    font-size: 32px;
}

.payment-card h2 {
    margin: 5px 0 8px;
    color: #1f2937;
}

.payment-description {
    color: #6b7280;
    font-size: 14px;
    margin-bottom: 25px;
}


.booking-info {
    display: flex;
    justify-content: space-between;

    padding: 15px;

    margin-bottom: 22px;

    background: #f8fafc;

    border-radius: 10px;
}

.booking-info span {
    color: #6b7280;
}

.booking-info strong {
    color: #1f2937;
}


.form-group {
    text-align: left;
    margin-bottom: 20px;
}

.form-group label {
    display: block;

    margin-bottom: 8px;

    font-weight: 600;

    color: #374151;
}

.form-group select {
    width: 100%;

    padding: 12px 14px;

    border: 1px solid #d1d5db;

    border-radius: 9px;

    background: white;

    font-size: 14px;

    outline: none;
}

.form-group select:focus {
    border-color: #4f46e5;
}



.pay-btn {
    width: 100%;

    padding: 13px;

    border: none;

    border-radius: 10px;

    background: #4f46e5;

    color: white;

    font-size: 15px;

    font-weight: 600;

    cursor: pointer;

    transition: 0.2s ease;
}

.pay-btn:hover {
    background: #4338ca;
}

.pay-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}


.error-message {
    margin-bottom: 18px;

    padding: 12px;

    border-radius: 9px;

    background: #fee2e2;

    color: #b91c1c;

    font-size: 14px;
}

.success-message {
    margin-bottom: 18px;

    padding: 12px;

    border-radius: 9px;

    background: #dcfce7;

    color: #15803d;

    font-size: 14px;
}


.back-link {
    display: block;

    margin-top: 20px;

    color: #4f46e5;

    text-decoration: none;

    font-size: 14px;
}

.back-link:hover {
    text-decoration: underline;
}


@media (max-width: 800px) {

    .payment-content {
        margin-left: 0;
        padding: 20px;
    }

}

@media (max-width: 600px) {

    .payment-card {
        padding: 25px 20px;
    }

}
</style>