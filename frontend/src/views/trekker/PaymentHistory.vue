<script setup>

import { onMounted } from "vue"
import { useTrekkerStore } from "@/stores/trekker"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

const trekkerStore = useTrekkerStore()


onMounted(async () => {

    try {

        await trekkerStore.fetchPaymentHistory()

    } catch (error) {

        console.error(
            "Payment History Error:",
            error
        )

    }

})

</script>


<template>

    <div class="payment-history-page">

        <Navbar />

        <div class="body">

            <Sidebar />

            <main class="payment-history-content">

                <!-- HEADER -->

                <div class="page-header">

                    <div>

                        <h1>
                            Payment History
                        </h1>

                        <p>
                            View all your trek payments
                        </p>

                    </div>

                </div>


                <!-- LOADING -->

                <div
                    v-if="trekkerStore.loading"
                    class="loading-message"
                >

                    Loading payment history...

                </div>


                <!-- ERROR -->

                <div
                    v-else-if="trekkerStore.error"
                    class="error-message"
                >

                    {{ trekkerStore.error }}

                </div>


                <!-- PAYMENTS -->

                <div
                    v-else-if="
                        trekkerStore.paymentHistory.length
                    "
                    class="payments-grid"
                >

                    <div
                        v-for="
                            payment in trekkerStore.paymentHistory
                        "
                        :key="payment.payment_id"
                        class="payment-card"
                    >

                        <!-- HEADER -->

                        <div class="payment-header">

                            <div class="payment-icon">
                                💳
                            </div>

                            <div>

                                <h2>
                                    {{ payment.trek_name }}
                                </h2>

                                <p>
                                    Payment #{{
                                        payment.payment_id
                                    }}
                                </p>

                            </div>

                        </div>


                        <!-- DETAILS -->

                        <div class="payment-details">

                            <div class="detail-row">

                                <span>
                                    Booking ID
                                </span>

                                <strong>
                                    #{{ payment.booking_id }}
                                </strong>

                            </div>


                            <div class="detail-row">

                                <span>
                                    Amount
                                </span>

                                <strong class="amount">
                                    ₹{{ payment.amount }}
                                </strong>

                            </div>


                            <div class="detail-row">

                                <span>
                                    Payment Method
                                </span>

                                <strong>
                                    {{ payment.payment_method }}
                                </strong>

                            </div>


                            <div class="detail-row">

                                <span>
                                    Paid At
                                </span>

                                <strong>
                                    {{ payment.paid_at }}
                                </strong>

                            </div>

                        </div>


                        <!-- STATUS -->

                        <div class="payment-footer">

                            <span
                                class="payment-status"
                                :class="
                                    payment.payment_status
                                "
                            >

                                {{ payment.payment_status }}

                            </span>

                        </div>

                    </div>

                </div>


                <!-- EMPTY -->

                <div
                    v-else
                    class="empty-message"
                >

                    <div class="empty-icon">
                        💳
                    </div>

                    <h2>
                        No Payment History
                    </h2>

                    <p>
                        You haven't made any payments yet.
                    </p>

                    <router-link
                        to="/trekker/bookings"
                        class="browse-btn"
                    >

                        View My Bookings

                    </router-link>

                </div>

            </main>

        </div>

    </div>

</template>


<style scoped>

.payment-history-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
}

.payment-history-content {
    flex: 1;
    margin-left: 250px;
    padding: 35px;
    min-height: calc(100vh - 70px);
    box-sizing: border-box;
}


/* HEADER */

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


/* GRID */

.payments-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 22px;
}


/* CARD */

.payment-card {
    background: white;
    border-radius: 18px;
    padding: 24px;

    box-shadow:
        0 6px 20px rgba(0, 0, 0, 0.06);

    transition: 0.2s ease;
}

.payment-card:hover {
    transform: translateY(-3px);
}


/* CARD HEADER */

.payment-header {
    display: flex;
    align-items: center;
    gap: 15px;

    padding-bottom: 18px;

    border-bottom: 1px solid #e5e7eb;
}

.payment-icon {
    width: 50px;
    height: 50px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 12px;

    background: #eef2ff;

    font-size: 24px;
}

.payment-header h2 {
    margin: 0 0 5px;

    font-size: 19px;
    color: #1f2937;
}

.payment-header p {
    margin: 0;

    font-size: 13px;
    color: #9ca3af;
}


/* DETAILS */

.payment-details {
    padding: 18px 0;
}

.detail-row {
    display: flex;
    justify-content: space-between;
    align-items: center;

    padding: 9px 0;

    gap: 20px;
}

.detail-row span {
    color: #6b7280;
    font-size: 14px;
}

.detail-row strong {
    color: #374151;
    font-size: 14px;
    text-align: right;
}

.detail-row .amount {
    color: #16a34a;
    font-size: 17px;
}


/* FOOTER */

.payment-footer {
    padding-top: 17px;

    border-top: 1px solid #e5e7eb;
}


/* STATUS */

.payment-status {
    display: inline-block;

    padding: 6px 13px;

    border-radius: 20px;

    font-size: 12px;
    font-weight: 700;

    text-transform: capitalize;
}

.payment-status.paid {
    background: #dcfce7;
    color: #15803d;
}

.payment-status.pending {
    background: #fef3c7;
    color: #b45309;
}

.payment-status.failed {
    background: #fee2e2;
    color: #b91c1c;
}


/* EMPTY */

.empty-message {
    background: white;

    padding: 60px 30px;

    text-align: center;

    border-radius: 18px;

    box-shadow:
        0 6px 20px rgba(0, 0, 0, 0.05);
}

.empty-icon {
    font-size: 50px;
    margin-bottom: 10px;
}

.empty-message h2 {
    margin: 5px 0 8px;

    color: #1f2937;
}

.empty-message p {
    color: #6b7280;

    margin-bottom: 25px;
}


/* BUTTON */

.browse-btn {
    display: inline-block;

    padding: 11px 20px;

    border-radius: 9px;

    background: #4f46e5;

    color: white;

    text-decoration: none;

    font-weight: 600;
}

.browse-btn:hover {
    background: #4338ca;
}


/* LOADING */

.loading-message {
    background: white;

    padding: 45px;

    text-align: center;

    border-radius: 15px;

    color: #6b7280;
}


/* ERROR */

.error-message {
    padding: 14px 18px;

    border-radius: 10px;

    background: #fee2e2;

    color: #b91c1c;
}


/* RESPONSIVE */

@media (max-width: 1000px) {

    .payments-grid {
        grid-template-columns: 1fr;
    }

}


@media (max-width: 800px) {

    .payment-history-content {
        margin-left: 0;
        padding: 20px;
    }

}


@media (max-width: 600px) {

    .detail-row {
        flex-direction: column;
        align-items: flex-start;
        gap: 4px;
    }

    .detail-row strong {
        text-align: left;
    }

}

</style>