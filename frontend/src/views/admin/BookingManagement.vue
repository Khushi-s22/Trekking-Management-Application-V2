<script setup>

import { onMounted } from "vue";
import { useAdminStore } from "@/stores/admin";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

const adminStore = useAdminStore();


// ================= FETCH BOOKINGS =================

onMounted(async () => {

    await adminStore.fetchBookings();

});


// ================= APPROVE =================

const approveBooking = async (bookingId) => {

    try {

        await adminStore.approveBooking(bookingId);

        alert("Booking approved successfully!");

    } catch (error) {

        alert(error.message);

    }

};


// ================= REJECT =================

const rejectBooking = async (bookingId) => {

    const confirmReject = confirm(
        "Are you sure you want to reject this booking?"
    );

    if (!confirmReject) {
        return;
    }

    try {

        await adminStore.rejectBooking(bookingId);

        alert("Booking rejected successfully!");

    } catch (error) {

        alert(error.message);

    }

};

</script>

<template>
    <div class="dashboard">

        <Navbar />

        <div class="body">

            <Sidebar />
             <main class="admin-content">


        <!-- ================= PAGE HEADER ================= -->

        <div class="page-header">

            <div>

                <h1>
                    Booking Management
                </h1>

                <p>
                    Manage TrekMate trek bookings
                </p>

            </div>

        </div>



        <!-- ================= BOOKING CARD ================= -->

        <div class="booking-section">


            <!-- SECTION HEADER -->

            <div class="section-header">

                <div>

                    <h2>
                        All Bookings
                    </h2>

                    <p>
                        Manage all trekker bookings
                    </p>

                </div>

            </div>



            <!-- ================= ERROR ================= -->

            <div
                v-if="adminStore.error"
                class="error-message"
            >

                {{ adminStore.error }}

            </div>



            <!-- ================= LOADING ================= -->

            <div
                v-if="adminStore.loading"
                class="loading-message"
            >

                Loading bookings...

            </div>



            <!-- ================= NO BOOKINGS ================= -->

            <div
                v-else-if="
                    adminStore.bookings.length === 0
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
                    v-for="booking in adminStore.bookings"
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


                        <!-- STATUS -->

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



                    <!-- DETAILS -->

                    <div class="booking-details">


                        <div class="booking-detail">

                            <span class="detail-label">
                                Trekker
                            </span>

                            <span class="detail-value">

                                {{ booking.trekker_name }}

                            </span>

                        </div>



                        <div class="booking-detail">

                            <span class="detail-label">
                                Email
                            </span>

                            <span class="detail-value">

                                {{ booking.trekker_email }}

                            </span>

                        </div>



                        <div class="booking-detail">

                            <span class="detail-label">
                                People
                            </span>

                            <span class="detail-value">

                                {{ booking.total_people }}

                            </span>

                        </div>



                        <div class="booking-detail">

                            <span class="detail-label">
                                Booking Date
                            </span>

                            <span class="detail-value">

                                {{ booking.booking_date }}

                            </span>

                        </div>



                        <div class="booking-detail">

                            <span class="detail-label">
                                Payment
                            </span>


                            <span
                                v-if="
                                    booking.payment_status ===
                                    'successful'
                                "
                                class="payment-success"
                            >

                                Successful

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


                            <span
                                v-else
                            >

                                {{ booking.payment_status }}

                            </span>

                        </div>


                    </div>



                    <!-- ACTIONS -->

                    <div
                        v-if="
                            booking.booking_status ===
                            'pending'
                        "
                        class="booking-actions"
                    >


                        <button
                            type="button"
                            class="approve-btn"
                            @click="
                                approveBooking(
                                    booking.booking_id
                                )
                            "
                        >

                            ✓ Approve

                        </button>


                        <button
                            type="button"
                            class="reject-btn"
                            @click="
                                rejectBooking(
                                    booking.booking_id
                                )
                            "
                        >

                            ✕ Reject

                        </button>


                    </div>


                    <!-- ALREADY PROCESSED -->

                    <div
                        v-else
                        class="booking-processed"
                    >

                        Booking already processed

                    </div>


                </div>


            </div>


        </div>


    </main>
        </div>
    </div>
</template>

<style scoped>

* {
    box-sizing: border-box;
}

.dashboard {
    min-height: 100vh;
    width: 100%;
    background: #f5f7fb;
}

.body {
    display: flex;
    width: calc(100% - 250px);
    margin-left: 250px;
    margin-top: 70px;
    min-width: 0;
}

.admin-content {
    flex: 1;
    padding: 40px;
    background: #f5f7fb;
    min-height: calc(100vh - 80px);
    overflow-y: auto;
}




.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 32px;
    font-weight: 700;
    color: #143d2a;
}

.page-header p {
    margin-top: 8px;
    margin-bottom: 0;
    font-size: 16px;
    color: #6b7280;
}



.booking-section {
    background: #ffffff;
    border-radius: 18px;
    padding: 28px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
}


.section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.section-header h2 {
    margin: 0;
    font-size: 24px;
    color: #143d2a;
    font-weight: 650;
}

.section-header p {
    margin: 7px 0 0;
    color: #777;
    font-size: 15px;
}



.error-message {
    background: #fee2e2;
    color: #b91c1c;
    border: 1px solid #fecaca;
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 20px;
    font-size: 15px;
}




.loading-message {
    text-align: center;
    padding: 45px 20px;
    color: #6b7280;
    font-size: 16px;
}



.empty-message {
    text-align: center;
    padding: 60px 20px;
    color: #777;
    font-size: 17px;
}



.booking-list {
    display: flex;
    flex-direction: column;
    gap: 20px;
}




.booking-card {
    border: 1px solid #e5e7eb;
    border-radius: 16px;
    padding: 22px;
    background: #ffffff;
    transition: 0.2s ease;
}

.booking-card:hover {
    box-shadow: 0 7px 20px rgba(0, 0, 0, 0.07);
    transform: translateY(-2px);
}




.booking-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 20px;
    padding-bottom: 18px;
    border-bottom: 1px solid #eeeeee;
}

.booking-top h3 {
    margin: 0;
    font-size: 19px;
    font-weight: 650;
    color: #222;
}

.trek-name {
    margin: 7px 0 0;
    color: #086b38;
    font-size: 16px;
    font-weight: 600;
}




.booking-status {
    padding: 7px 14px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    white-space: nowrap;
}

.booking-status.pending {
    background: #fff4cc;
    color: #9a6700;
}

.booking-status.confirmed {
    background: #dcfce7;
    color: #15803d;
}

.booking-status.cancelled {
    background: #fee2e2;
    color: #dc2626;
}



.booking-details {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 18px;
    padding: 22px 0;
}

.booking-detail {
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.detail-label {
    font-size: 13px;
    color: #8a8a8a;
    font-weight: 500;
}

.detail-value {
    font-size: 15px;
    color: #222;
    font-weight: 600;
    word-break: break-word;
}




.payment-success {
    color: #15803d;
    font-weight: 600;
}

.payment-pending {
    color: #d97706;
    font-weight: 600;
}

.payment-failed {
    color: #dc2626;
    font-weight: 600;
}




.booking-actions {
    display: flex;
    justify-content: flex-end;
    gap: 12px;
    padding-top: 18px;
    border-top: 1px solid #eeeeee;
}


/* APPROVE */

.approve-btn {
    border: none;
    background: #086b38;
    color: white;
    padding: 10px 18px;
    border-radius: 9px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s ease;
}

.approve-btn:hover {
    background: #07572e;
    transform: translateY(-1px);
}


/* REJECT */

.reject-btn {
    border: none;
    background: #ef4444;
    color: white;
    padding: 10px 18px;
    border-radius: 9px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s ease;
}

.reject-btn:hover {
    background: #dc2626;
    transform: translateY(-1px);
}




.booking-processed {
    border-top: 1px solid #eeeeee;
    padding-top: 15px;
    color: #888;
    font-size: 14px;
    text-align: right;
}




@media (max-width: 1100px) {

    .booking-details {
        grid-template-columns: repeat(3, 1fr);
    }

}


@media (max-width: 750px) {

    .admin-content {
        padding: 25px 18px;
    }

    .booking-section {
        padding: 20px;
    }

    .booking-top {
        flex-direction: column;
    }

    .booking-details {
        grid-template-columns: repeat(2, 1fr);
    }

    .booking-actions {
        justify-content: flex-start;
    }

}


@media (max-width: 500px) {

    .booking-details {
        grid-template-columns: 1fr;
    }

    .booking-actions {
        flex-direction: column;
    }

    .approve-btn,
    .reject-btn {
        width: 100%;
    }

}
</style>