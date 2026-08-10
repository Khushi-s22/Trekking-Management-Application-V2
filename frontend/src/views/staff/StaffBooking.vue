<script setup>

import { onMounted } from "vue"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

import { useStaffStore } from "@/stores/staff"

const staffStore = useStaffStore()

onMounted(async () => {

    try {

        await staffStore.fetchStaffBookings()

    } catch (error) {

        console.error("Bookings Error:", error)

    }

})

const getBookingStatusClass = (status) => {

    if (status === "confirmed") {
        return "confirmed"
    }

    if (status === "pending") {
        return "pending"
    }

    if (status === "cancelled") {
        return "cancelled"
    }

    return ""

}

const getPaymentStatusClass = (status) => {

    if (status === "paid") {
        return "paid"
    }

    if (status === "pending") {
        return "payment-pending"
    }

    if (status === "failed") {
        return "failed"
    }

    return ""

}

</script>

<template>
    <div class="staff-page">
        <Navbar />

        <div class="body">

        <Sidebar />

        <main class="staff-content">


            <!-- ================= PAGE HEADER ================= -->

            <div class="page-header">

                <div>

                    <h1>
                        Booking Management
                    </h1>

                    <p>
                        Manage bookings for your assigned treks
                    </p>

                </div>

            </div>



            <!-- ================= BOOKING SECTION ================= -->

            <div class="booking-section">


                <!-- SECTION HEADER -->

                <div class="section-header">

                    <div>

                        <h2>
                            Trekker Bookings
                        </h2>

                        <p>
                            View and manage bookings of your assigned treks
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

                    Loading bookings...

                </div>



                <!-- ================= NO BOOKINGS ================= -->

                <div
                    v-else-if="
                        staffStore.bookings.length === 0
                    "
                    class="empty-message"
                >

                    No bookings found.

                </div>



                <!-- ================= BOOKINGS ================= -->

                <div
                    v-else
                    class="booking-list"
                >


                    <!-- ================= SINGLE BOOKING ================= -->

                    <div
                        v-for="booking in staffStore.bookings"
                        :key="booking.booking_id"
                        class="booking-card"
                    >


                        <!-- TOP -->

                        <div class="booking-top">


                            <div>

                                <h3>

                                    Booking
                                    #{{ booking.booking_id }}

                                </h3>

                                <p class="trek-name">

                                    {{ booking.trek_name }}

                                </p>

                            </div>



                            <!-- BOOKING STATUS -->

                            <span
                                v-if="
                                    booking.booking_status ===
                                    'pending'
                                "
                                class="booking-status pending"
                            >

                                Pending

                            </span>


                            <span
                                v-else-if="
                                    booking.booking_status ===
                                    'confirmed'
                                "
                                class="booking-status confirmed"
                            >

                                Confirmed

                            </span>


                            <span
                                v-else-if="
                                    booking.booking_status ===
                                    'cancelled'
                                "
                                class="booking-status cancelled"
                            >

                                Cancelled

                            </span>


                            <span
                                v-else
                                class="booking-status"
                            >

                                {{ booking.booking_status }}

                            </span>


                        </div>



                        <!-- ================= DETAILS ================= -->

                        <div class="booking-details">


                            <!-- TREKKER -->

                            <div class="booking-detail">

                                <span class="detail-label">
                                    Trekker
                                </span>

                                <span class="detail-value">

                                    {{ booking.trekker_name }}

                                </span>

                            </div>



                            <!-- EMAIL -->

                            <div class="booking-detail">

                                <span class="detail-label">
                                    Email
                                </span>

                                <span class="detail-value">

                                    {{ booking.trekker_email }}

                                </span>

                            </div>



                            <!-- PEOPLE -->

                            <div class="booking-detail">

                                <span class="detail-label">
                                    People
                                </span>

                                <span class="detail-value">

                                    {{ booking.total_people }}

                                </span>

                            </div>



                            <!-- BOOKING DATE -->

                            <div class="booking-detail">

                                <span class="detail-label">
                                    Booking Date
                                </span>

                                <span class="detail-value">

                                    {{ booking.booking_date }}

                                </span>

                            </div>



                            <!-- PAYMENT -->

                            <div class="booking-detail">

                                <span class="detail-label">
                                    Payment
                                </span>


                                <span
                                    v-if="
                                        booking.payment_status ===
                                        'paid'
                                    "
                                    class="payment-success"
                                >

                                    Paid

                                </span>


                                <span
                                    v-else-if="
                                        booking.payment_status ===
                                        'pending'
                                    "
                                    class="payment-pending"
                                >

                                    Pending

                                </span>


                                <span
                                    v-else-if="
                                        booking.payment_status ===
                                        'failed'
                                    "
                                    class="payment-failed"
                                >

                                    Failed

                                </span>


                                <span v-else>

                                    {{ booking.payment_status }}

                                </span>

                            </div>


                        </div>



                        <!-- ================= BOOKING INFO ================= -->

                        <div class="booking-footer">

                            <span>
                                Trek ID:
                                {{ booking.trek_id }}
                            </span>

                            <span>
                                Booking ID:
                                {{ booking.booking_id }}
                            </span>

                        </div>


                    </div>


                </div>


            </div>


        </main>

    </div>

    </div>
</template>

<style scoped>

.staff-content {
    margin-left: 250px;
    padding: 90px 35px 40px;
    min-height: 100vh;

    background: var(--bg-color, #f5f7fb);
    color: var(--text-color, #222);
}


.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 30px;
    font-weight: 700;
}

.page-header p {
    margin-top: 7px;
    color: #777;
    font-size: 15px;
}


.booking-section {
    width: 100%;
}



.section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;

    margin-bottom: 20px;
}

.section-header h2 {
    margin: 0;
    font-size: 21px;
    font-weight: 650;
}

.section-header p {
    margin: 6px 0 0;
    color: #777;
    font-size: 14px;
}


.booking-list {
    display: flex;
    flex-direction: column;
    gap: 18px;
}



.booking-card {
    background: var(--card-bg, #ffffff);

    border: 1px solid var(--border-color, #e5e7eb);

    border-radius: 14px;

    padding: 24px;

    box-shadow:
        0 4px 14px rgba(0, 0, 0, 0.05);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}

.booking-card:hover {
    transform: translateY(-2px);

    box-shadow:
        0 8px 22px rgba(0, 0, 0, 0.08);
}



.booking-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;

    padding-bottom: 18px;

    border-bottom: 1px solid var(--border-color, #eeeeee);
}

.booking-top h3 {
    margin: 0;

    font-size: 18px;
    font-weight: 650;
}

.trek-name {
    margin: 7px 0 0;

    font-size: 15px;
    font-weight: 600;

    color: #536dfe;
}



.booking-status {
    padding: 6px 13px;

    border-radius: 20px;

    font-size: 12px;
    font-weight: 600;

    text-transform: capitalize;
}


/* Pending */

.booking-status.pending {
    background: #fff4d6;
    color: #a66a00;
}


/* Confirmed */

.booking-status.confirmed {
    background: #dcfce7;
    color: #15803d;
}


/* Cancelled */

.booking-status.cancelled {
    background: #fee2e2;
    color: #dc2626;
}



.booking-details {
    display: grid;

    grid-template-columns:
        repeat(5, 1fr);

    gap: 18px;

    padding: 22px 0;
}


.booking-detail {
    display: flex;
    flex-direction: column;

    gap: 7px;
}


.detail-label {
    font-size: 12px;

    color: #8a8a8a;

    font-weight: 500;

    text-transform: uppercase;

    letter-spacing: 0.4px;
}


.detail-value {
    font-size: 14px;

    font-weight: 600;

    word-break: break-word;
}


.payment-success {
    color: #15803d;

    font-weight: 650;

    text-transform: capitalize;
}


.payment-pending {
    color: #b7791f;

    font-weight: 650;

    text-transform: capitalize;
}


.payment-failed {
    color: #dc2626;

    font-weight: 650;

    text-transform: capitalize;
}



.booking-footer {
    display: flex;

    justify-content: space-between;

    padding-top: 15px;

    border-top: 1px solid var(--border-color, #eeeeee);

    font-size: 12px;

    color: #888;
}



.error-message {
    padding: 14px 18px;

    margin-bottom: 20px;

    border-radius: 10px;

    background: #fee2e2;

    color: #b91c1c;

    border: 1px solid #fecaca;

    font-size: 14px;
}


.loading-message {
    padding: 35px;

    text-align: center;

    color: #777;

    font-size: 15px;
}



.empty-message {
    padding: 50px 20px;

    text-align: center;

    background: var(--card-bg, #ffffff);

    border: 1px dashed #d1d5db;

    border-radius: 14px;

    color: #777;

    font-size: 15px;
}


.dark .staff-content {
    background: #111827;

    color: #f3f4f6;
}

.dark .booking-card {
    background: #1f2937;

    border-color: #374151;

    box-shadow:
        0 4px 15px rgba(0, 0, 0, 0.25);
}

.dark .booking-top {
    border-color: #374151;
}

.dark .booking-footer {
    border-color: #374151;
}

.dark .page-header p,
.dark .section-header p {
    color: #9ca3af;
}

.dark .detail-label {
    color: #9ca3af;
}

.dark .empty-message {
    background: #1f2937;

    border-color: #374151;

    color: #9ca3af;
}



@media (max-width: 1100px) {

    .booking-details {
        grid-template-columns:
            repeat(3, 1fr);
    }

}


@media (max-width: 800px) {

    .staff-content {
        margin-left: 0;

        padding: 80px 20px 30px;
    }

    .booking-details {
        grid-template-columns:
            repeat(2, 1fr);
    }

}


@media (max-width: 550px) {

    .page-header h1 {
        font-size: 24px;
    }

    .booking-card {
        padding: 18px;
    }

    .booking-top {
        flex-direction: column;

        gap: 12px;
    }

    .booking-details {
        grid-template-columns: 1fr;
    }

    .booking-footer {
        flex-direction: column;

        gap: 6px;
    }

}
</style>