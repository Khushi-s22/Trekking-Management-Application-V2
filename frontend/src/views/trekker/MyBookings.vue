<script setup>
import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"
import { onMounted } from "vue"
import { useTrekkerStore } from "@/stores/trekker"

const trekkerStore = useTrekkerStore()


// ================= FETCH BOOKINGS =================

onMounted(async () => {

    try {

        await trekkerStore.fetchMyBookings()

    } catch (error) {

        console.error(
            "Bookings Error:",
            error
        )

    }

})


// ================= CANCEL BOOKING =================

const cancelBooking = async (bookingId) => {

    const confirmCancel = confirm(
        "Are you sure you want to cancel this booking?"
    )

    if (!confirmCancel) {
        return
    }

    try {

        await trekkerStore.cancelBooking(
            bookingId
        )

        // Refresh bookings after cancellation

        await trekkerStore.fetchMyBookings()

    } catch (error) {

        console.error(
            "Cancel Booking Error:",
            error
        )

    }

}

</script>

<template>

    <div class="bookings-page">

        <Navbar />

        <div class="body">

            <Sidebar />

            <main class="bookings-content">

                <!-- HEADER -->

                <div class="page-header">

                    <div>

                        <h1>
                            My Bookings
                        </h1>

                        <p>
                            View and manage your trek bookings
                        </p>

                    </div>

                </div>


                <!-- LOADING -->

                <div
                    v-if="trekkerStore.loading"
                    class="loading-message"
                >

                    Loading bookings...

                </div>


                <!-- ERROR -->

                <div
                    v-else-if="trekkerStore.error"
                    class="error-message"
                >

                    {{ trekkerStore.error }}

                </div>


                <!-- BOOKINGS -->

                <div
                    v-else-if="trekkerStore.bookings.length"
                    class="bookings-grid"
                >

                    <div
                        v-for="booking in trekkerStore.bookings"
                        :key="booking.booking_id"
                        class="booking-card"
                    >

                        <!-- CARD HEADER -->

                        <div class="booking-header">

                            <div>

                                <h2>
                                    {{ booking.trek_name }}
                                </h2>

                                <p>
                                    Booking #{{ booking.booking_id }}
                                </p>

                            </div>


                            <span
                                class="status-badge"
                                :class="booking.booking_status"
                            >

                                {{ booking.booking_status }}

                            </span>

                        </div>


                        <!-- DETAILS -->

                        <div class="booking-details">

                            <div class="detail-item">

                                <span>
                                    📅 Booking Date
                                </span>

                                <strong>
                                    {{ booking.booking_date }}
                                </strong>

                            </div>


                            <div class="detail-item">

                                <span>
                                    👥 People
                                </span>

                                <strong>
                                    {{ booking.total_people }}
                                </strong>

                            </div>


                            <div class="detail-item">

                                <span>
                                    💳 Payment
                                </span>

                                <strong
                                    :class="[
                                        'payment-status',
                                        booking.payment_status
                                    ]"
                                >

                                    {{
                                        booking.payment_status
                                    }}

                                </strong>

                            </div>

                        </div>


                        <!-- ACTION -->

                        <div class="booking-footer">

                            <router-link
        v-if="
            booking.booking_status !== 'cancelled' &&
            booking.booking_payment_status !== 'paid'
        "
        :to="{
            path: '/trekker/payment',
            query: {
                booking_id: booking.booking_id
            }
        }"
        class="pay-btn"
    >

        💳 Pay Now
        </router-link>


                            <button
                                v-if="
                                    booking.booking_status !==
                                    'cancelled'&&
                                    booking.booking_payment_status !== 'paid'
                                "
                                class="cancel-btn"
                                @click="
                                    cancelBooking(
                                        booking.booking_id
                                    )
                                "
                            >

                                Cancel Booking

                            </button>

                            

                            <span
                            v-else-if="
                            booking.booking_payment_status === 'paid'
                            "
                            class="paid-text"
                            >

                            ✅ Payment Completed

                            </span>


                            <span
                                v-else
                                class="cancelled-text"
                            >

                                Booking Cancelled

                            </span>
                            <router-link
                            v-if="
                            booking.booking_status === 'approved' ||
                            booking.booking_status === 'confirmed'
                            "
                            :to="{
                            path: '/trekker/review',
                            query: {
                            trek_id: booking.trek_id
                                }
                            }"
                            class="review-btn"
                            >
                                ⭐ Add Review
                            </router-link>



                        </div>

                    </div>

                </div>


                <!-- EMPTY -->

                <div
                    v-else
                    class="empty-message"
                >

                    <div class="empty-icon">
                        🏔️
                    </div>

                    <h2>
                        No Bookings Yet
                    </h2>

                    <p>
                        You haven't booked any treks yet.
                    </p>

                    <router-link
                        to="/trekker/dashboard"
                        class="browse-btn"
                    >

                        Browse Treks

                    </router-link>

                </div>

            </main>

        </div>

    </div>

</template>

<style scoped>

.bookings-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
}

.bookings-content {
    flex: 1;
    margin-left: 250px;
    padding: 30px;
    min-height: calc(100vh - 70px);
    box-sizing: border-box;
}



.page-header {
    margin-bottom: 25px;
}

.page-header h1 {
    margin: 0 0 8px;
    color: #1f2937;
    font-size: 30px;
}

.page-header p {
    margin: 0;
    color: #6b7280;
}


.bookings-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 22px;
}



.booking-card {
    background: white;
    border-radius: 18px;
    padding: 24px;

    box-shadow:
        0 6px 20px rgba(0, 0, 0, 0.06);

    transition: 0.2s ease;
}

.booking-card:hover {
    transform: translateY(-3px);
}


.booking-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;

    gap: 15px;

    padding-bottom: 18px;
    border-bottom: 1px solid #e5e7eb;
}

.booking-header h2 {
    margin: 0 0 5px;
    color: #1f2937;
    font-size: 20px;
}

.booking-header p {
    margin: 0;
    color: #9ca3af;
    font-size: 13px;
}


.status-badge {
    padding: 6px 12px;
    border-radius: 20px;

    font-size: 12px;
    font-weight: 700;

    text-transform: capitalize;
}

.status-badge.confirmed {
    background: #dcfce7;
    color: #15803d;
}

.status-badge.pending {
    background: #fef3c7;
    color: #b45309;
}

.status-badge.cancelled {
    background: #fee2e2;
    color: #b91c1c;
}


.booking-details {
    display: grid;
    grid-template-columns: repeat(3, 1fr);

    gap: 15px;

    padding: 20px 0;
}

.detail-item span {
    display: block;

    color: #9ca3af;
    font-size: 12px;

    margin-bottom: 6px;
}

.detail-item strong {
    color: #374151;
    font-size: 14px;
}


.payment-status {
    text-transform: capitalize;
}

.payment-status.paid {
    color: #16a34a;
}

.payment-status.pending {
    color: #d97706;
}

.payment-status.failed {
    color: #dc2626;
}


.booking-footer {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 12px;

    padding-top: 18px;
    border-top: 1px solid #e5e7eb;
}

.pay-btn {
    display: inline-block;

    padding: 10px 18px;

    border-radius: 9px;

    background: #4f46e5;
    color: white;

    text-decoration: none;

    font-weight: 600;

    font-size: 14px;

    transition: 0.2s ease;
}

.pay-btn:hover {
    background: #4338ca;
}

.cancel-btn {
    padding: 10px 18px;

    border: none;
    border-radius: 9px;

    background: #fee2e2;
    color: #b91c1c;

    font-weight: 600;
    cursor: pointer;
}

.paid-text {
    color: #15803d;
    font-weight: 600;
    font-size: 14px;
}

.cancelled-text {
    color: #9ca3af;
    font-size: 14px;
}


.cancel-btn {
    border: none;

    padding: 10px 18px;

    border-radius: 9px;

    background: #fee2e2;
    color: #b91c1c;

    font-weight: 600;

    cursor: pointer;

    transition: 0.2s ease;
}

.cancel-btn:hover {
    background: #fecaca;
}

.cancelled-text {
    color: #9ca3af;
    font-size: 13px;
}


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


.loading-message {
    background: white;

    padding: 45px;

    text-align: center;

    border-radius: 15px;

    color: #6b7280;
}


.error-message {
    padding: 14px 18px;

    border-radius: 10px;

    background: #fee2e2;
    color: #b91c1c;
}


@media (max-width: 1000px) {

    .bookings-grid {
        grid-template-columns: 1fr;
    }

}


@media (max-width: 800px) {

    .bookings-content {
        margin-left: 0;
        padding: 20px;
    }

}


@media (max-width: 600px) {

    .booking-details {
        grid-template-columns: 1fr;
    }

    .booking-header {
        flex-direction: column;
    }

    .booking-footer {
        justify-content: stretch;
    }

    .cancel-btn {
        width: 100%;
    }

}
</style>
