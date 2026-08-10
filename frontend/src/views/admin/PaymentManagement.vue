<script setup>

import { onMounted } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { useAdminStore } from "@/stores/admin";


// ================= STORE =================

const adminStore = useAdminStore();


// ================= FETCH PAYMENTS =================

onMounted(async () => {

    await Promise.all([
        adminStore.fetchPayments(),
        adminStore.fetchPaymentReport()
    ]);

});

</script>

<template>

    <div class="admin-page">

        <!-- NAVBAR -->

        <Navbar />


        <div class="body">

            <!-- SIDEBAR -->

            <Sidebar />


            <!-- MAIN CONTENT -->

            <main class="admin-content">


                <!-- PAGE HEADER -->

                <div class="page-header">

                    <div>

                        <h1>
                            Payment Management
                        </h1>

                        <p>
                            Manage TrekMate payment transactions
                        </p>

                    </div>

                </div>



                <!-- PAYMENT REPORT -->

                <div class="payment-summary">


                    <!-- TOTAL -->

                    <div class="summary-card">

                        <div class="summary-icon">
                            💳
                        </div>

                        <div>

                            <h3>
                                {{ adminStore.totalPayments }}
                            </h3>

                            <p>
                                Total Payments
                            </p>

                        </div>

                    </div>



                    <!-- SUCCESSFUL -->

                    <div class="summary-card">

                        <div class="summary-icon">
                            ✅
                        </div>

                        <div>

                            <h3>
                                {{ adminStore.successfulPayments }}
                            </h3>

                            <p>
                                Successful Payments
                            </p>

                        </div>

                    </div>



                    <!-- PENDING -->

                    <div class="summary-card">

                        <div class="summary-icon">
                            ⏳
                        </div>

                        <div>

                            <h3>
                                {{ adminStore.pendingPayments }}
                            </h3>

                            <p>
                                Pending Payments
                            </p>

                        </div>

                    </div>



                    <!-- FAILED -->

                    <div class="summary-card">

                        <div class="summary-icon">
                            ❌
                        </div>

                        <div>

                            <h3>
                                {{ adminStore.failedPayments }}
                            </h3>

                            <p>
                                Failed Payments
                            </p>

                        </div>

                    </div>



                    <!-- REVENUE -->

                    <div class="summary-card revenue-card">

                        <div class="summary-icon">
                            💰
                        </div>

                        <div>

                            <h3>
                                ₹{{ adminStore.totalRevenue }}
                            </h3>

                            <p>
                                Total Revenue
                            </p>

                        </div>

                    </div>


                </div>



                <!-- PAYMENT SECTION -->

                <div class="payment-section">


                    <div class="section-header">

                        <div>

                            <h2>
                                All Payments
                            </h2>

                            <p>
                                View all TrekMate payment transactions
                            </p>

                        </div>

                    </div>



                    <!-- ERROR -->

                    <div
                        v-if="adminStore.error"
                        class="error-message"
                    >

                        {{ adminStore.error }}

                    </div>



                    <!-- NO PAYMENTS -->

                    <div
                        v-if="
                            adminStore.payments.length === 0
                        "
                        class="empty-message"
                    >

                        No payments found.

                    </div>



                    <!-- PAYMENT TABLE -->

                    <div
                        v-else
                        class="payment-table-wrapper"
                    >

                        <table class="payment-table">

                            <thead>

                                <tr>

                                    <th>
                                        Payment ID
                                    </th>

                                    <th>
                                        Trekker
                                    </th>

                                    <th>
                                        Email
                                    </th>

                                    <th>
                                        Trek
                                    </th>

                                    <th>
                                        Amount
                                    </th>

                                    <th>
                                        Method
                                    </th>

                                    <th>
                                        Status
                                    </th>

                                    <th>
                                        Paid At
                                    </th>

                                </tr>

                            </thead>


                            <tbody>

                                <tr
                                    v-for="
                                        payment in adminStore.payments
                                    "
                                    :key="payment.payment_id"
                                >

                                    <td>
                                        #{{ payment.payment_id }}
                                    </td>


                                    <td>
                                        {{ payment.trekker_name }}
                                    </td>


                                    <td>
                                        {{ payment.trekker_email }}
                                    </td>


                                    <td>
                                        {{ payment.trek_name }}
                                    </td>


                                    <td class="amount">
                                        ₹{{ payment.amount }}
                                    </td>


                                    <td>
                                        {{ payment.payment_method }}
                                    </td>


                                    <td>

                                        <span
                                            v-if="
                                                payment.payment_status ===
                                                'paid'
                                            "
                                            class="payment-status paid"
                                        >
                                            Paid
                                        </span>


                                        <span
                                            v-else-if="
                                                payment.payment_status ===
                                                'pending'
                                            "
                                            class="payment-status pending"
                                        >
                                            Pending
                                        </span>


                                        <span
                                            v-else-if="
                                                payment.payment_status ===
                                                'failed'
                                            "
                                            class="payment-status failed"
                                        >
                                            Failed
                                        </span>


                                        <span
                                            v-else
                                            class="payment-status"
                                        >
                                            {{ payment.payment_status }}
                                        </span>

                                    </td>


                                    <td>
                                        {{ payment.paid_at || "—" }}
                                    </td>

                                </tr>

                            </tbody>

                        </table>

                    </div>


                </div>


            </main>

        </div>

    </div>

</template>

<style scoped>

.body {
    display: flex;
    min-height: calc(100vh - 80px);
    background: #f5f7fb;
}


.admin-content {
    flex: 1;
    margin-left: 323px;
    padding: 110px 40px 40px;
    min-height: 100vh;
    box-sizing: border-box;
}


.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 38px;
    font-weight: 600;
    color: #123d27;
}

.page-header p {
    margin: 8px 0 0;
    font-size: 18px;
    color: #6b7280;
}


.payment-summary {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 20px;
    margin-bottom: 30px;
}

.summary-card {
    background: white;
    border-radius: 18px;
    padding: 22px;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
    min-height: 100px;
    box-sizing: border-box;
}

.summary-icon {
    width: 55px;
    height: 55px;
    border-radius: 15px;
    background: #e7f5ed;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 25px;
    flex-shrink: 0;
}

.summary-card h3 {
    margin: 0;
    font-size: 27px;
    font-weight: 600;
    color: #123d27;
}

.summary-card p {
    margin: 5px 0 0;
    font-size: 14px;
    color: #6b7280;
}


.revenue-card {
    background: #075f2f;
}

.revenue-card h3,
.revenue-card p {
    color: white;
}

.revenue-card .summary-icon {
    background: rgba(255, 255, 255, 0.18);
}


.payment-section {
    background: white;
    border-radius: 20px;
    padding: 30px;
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
    font-size: 26px;
    font-weight: 600;
    color: #123d27;
}

.section-header p {
    margin: 6px 0 0;
    color: #777;
    font-size: 15px;
}


.error-message {
    padding: 14px 18px;
    margin-bottom: 20px;
    border-radius: 10px;
    background: #fee2e2;
    color: #b91c1c;
    font-size: 14px;
}


.empty-message {
    min-height: 250px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #6b7280;
    font-size: 18px;
}


.payment-table-wrapper {
    width: 100%;
    overflow-x: auto;
}


.payment-table {
    width: 100%;
    border-collapse: collapse;
    min-width: 950px;
}


.payment-table thead {
    background: #f4f7f5;
}

.payment-table th {
    padding: 16px 14px;
    text-align: left;
    font-size: 13px;
    font-weight: 600;
    color: #123d27;
    white-space: nowrap;
    border-bottom: 1px solid #e5e7eb;
}



.payment-table td {
    padding: 17px 14px;
    font-size: 14px;
    color: #374151;
    border-bottom: 1px solid #eeeeee;
    vertical-align: middle;
}

.payment-table tbody tr {
    transition: 0.2s ease;
}

.payment-table tbody tr:hover {
    background: #f8faf9;
}



.payment-table td:first-child {
    font-weight: 600;
    color: #075f2f;
}


.payment-table .amount {
    font-weight: 600;
    color: #075f2f;
    white-space: nowrap;
}


.payment-status {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    white-space: nowrap;
}


/* PAID */

.payment-status.paid {
    background: #dcfce7;
    color: #166534;
}


/* PENDING */

.payment-status.pending {
    background: #fef3c7;
    color: #a16207;
}


/* FAILED */

.payment-status.failed {
    background: #fee2e2;
    color: #b91c1c;
}



@media (max-width: 1300px) {

    .payment-summary {
        grid-template-columns: repeat(3, 1fr);
    }

}


@media (max-width: 1000px) {

    .admin-content {
        margin-left: 280px;
        padding: 105px 25px 30px;
    }

    .payment-summary {
        grid-template-columns: repeat(2, 1fr);
    }

}


@media (max-width: 700px) {

    .admin-content {
        margin-left: 0;
        padding: 100px 15px 25px;
    }

    .payment-summary {
        grid-template-columns: 1fr;
    }

    .payment-section {
        padding: 20px;
    }

    .page-header h1 {
        font-size: 30px;
    }

}

</style>