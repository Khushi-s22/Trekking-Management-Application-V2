<script setup>

import { onMounted, ref } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { useAdminStore } from "@/stores/admin";


const adminStore = useAdminStore();


// Add Staff Modal
const showAddStaff = ref(false);


// Staff Form
const staffForm = ref({

    staff_name: "",
    email: "",
    phone_no: "",
    password: ""

});


const successMessage = ref("");
const formError = ref("");


// Fetch Staff
onMounted(() => {

    adminStore.fetchStaff();

});


// ================= ADD STAFF =================

const addStaff = async () => {

    successMessage.value = "";
    formError.value = "";

    try {

        await adminStore.createStaff({

            staff_name: staffForm.value.staff_name,
            email: staffForm.value.email,
            phone_no: staffForm.value.phone_no,
            password: staffForm.value.password

        });


        successMessage.value = "Staff created successfully!";


        // Clear form
        staffForm.value = {

            staff_name: "",
            email: "",
            phone_no: "",
            password: ""

        };


        // Close modal
        showAddStaff.value = false;


        // Refresh staff list
        await adminStore.fetchStaff();


    } catch (error) {

        formError.value = error.message;

    }

};


// ================= DELETE STAFF =================

const deleteStaff = async (staffId) => {

    const confirmDelete = confirm(
        "Are you sure you want to delete this staff?"
    );


    if (!confirmDelete) {

        return;

    }


    try {

        await adminStore.deleteStaff(staffId);

        alert("Staff deleted successfully!");


    } catch (error) {

        alert(error.message);

    }

};

</script>

<template>

    <div class="staff-page">

        <!-- Navbar -->
        <Navbar />


        <div class="body">

            <!-- Sidebar -->
            <Sidebar />


            <!-- Main Content -->
            <div class="content">

                <!-- Header -->
                <div class="page-header">

                    <div>

                        <h1>
                            Staff Management
                        </h1>

                        <p>
                            Manage TrekMate staff members
                        </p>

                    </div>


                    <button
                        class="add-btn"
                        @click="showAddStaff = true"
                    >
                        + Add Staff
                    </button>

                </div>


                <!-- Staff Table -->

                <div class="staff-card">

                    <div class="card-header">

                        <h2>
                            All Staff
                        </h2>

                    </div>


                    <div class="table-container">

                        <table>

                            <thead>

                                <tr>

                                    <th>Name</th>

                                    <th>Email</th>

                                    <th>Phone</th>

                                    <th>Actions</th>

                                </tr>

                            </thead>


                            <tbody>

                                <tr
                                v-for="staff in adminStore.staff"
                                :key="staff.staff_id"
                                >

                                    <td>
                                        {{ staff.staff_name }}
                                    </td>

                                    <td>
                                        {{ staff.email }}
                                    </td>

                                    <td>
                                        {{ staff.phone_no }}
                                    </td>
                                

                                    <td>
                                
                                    <button 
                                    class="delete-btn"
                                    @click="deleteStaff(staff.staff_id)">
                                        Delete
                                    </button>

                                    </td>

                                </tr>


                                <tr v-if="adminStore.staff.length === 0">

                                    <td
                                    colspan="6"
                                    style="text-align:center;"
                                    >
                                    No staff found
                                    </td>

                                </tr>

                            </tbody>

                        </table>

                    </div>

                    <div
                    v-if="showAddStaff"
                    class="modal-overlay"
                    >
                        <div class="staff-modal">

                                <div class="modal-header">

                                    <h2>Add New Staff</h2>

                                    <button
                                    type="button"
                                    class="close-btn"
                                    @click="showAddStaff = false"
                                    >
                                        ×
                                    </button>

                                </div>


                                <form @submit.prevent="addStaff">

                                    <div class="form-group">

                                        <label>Staff Name</label>

                                        <input
                                        type="text"
                                        v-model="staffForm.staff_name"
                                        placeholder="Enter staff name"
                                        required
                                        >

                                    </div>


                                    <div class="form-group">

                                        <label>Email</label>

                                        <input
                                            type="email"
                                            v-model="staffForm.email"
                                            placeholder="Enter email"
                                            required
                                        >

                                    </div>


                                    <div class="form-group">

                                        <label>Phone Number</label>

                                        <input
                                        type="text"
                                        v-model="staffForm.phone_no"
                                        placeholder="Enter phone number"
                                        required
                                        >

                                    </div>


                                    <div class="form-group">

                                        <label>Password</label>

                                        <input
                                        type="password"
                                        v-model="staffForm.password"
                                        placeholder="Enter password"
                                        required
                                        >

                                    </div>


                                    <p
                                    v-if="formError"
                                    class="form-error"
                                    >
                                    {{ formError }}
                                    </p>


                                    <div class="modal-actions">

                                        <button
                                        type="button"
                                        class="cancel-btn"
                                        @click="showAddStaff = false"
                                    >
                                        Cancel
                                        </button>

                                        <button
                                        type="submit"
                                        class="save-btn"
                                        >
                                        Save Staff
                                        </button>

                                    </div>

                                </form>

                        </div>
                    </div>

                </div>

            </div>

        </div>

    </div>

</template>


<style scoped>

.staff-page {
    min-height: 100vh;
    background: #f5f7f6;
}


/* Main Content */

.content {

    margin-left: 250px;

    padding: 35px;

    padding-top: 100px;

    min-height: calc(100vh - 70px);

}


/* Header */

.page-header {

    display: flex;

    justify-content: space-between;

    align-items: center;

    margin-bottom: 30px;

}


.page-header h1 {

    margin: 0;

    font-size: 30px;

    color: #123c27;

}


.page-header p {

    margin-top: 7px;

    color: #777;

}


/* Add Button */

.add-btn {

    border: none;

    background: #08783a;

    color: white;

    padding: 12px 20px;

    border-radius: 10px;

    font-size: 15px;

    cursor: pointer;

}


.add-btn:hover {

    background: #05652f;

}


/* Staff Card */

.staff-card {

    background: white;

    border-radius: 15px;

    padding: 25px;

    box-shadow: 0 5px 20px rgba(0,0,0,.08);

}


.card-header h2 {

    margin: 0 0 20px;

    font-size: 21px;

    color: #123c27;

}


/* Table */

.table-container {

    overflow-x: auto;

}


table {

    width: 100%;

    border-collapse: collapse;

}


th {

    text-align: left;

    padding: 15px;

    background: #f0f5f2;

    color: #345;

}


td {

    padding: 15px;

    border-bottom: 1px solid #eee;

}


tr:hover {

    background: #fafafa;

}


/* Action Buttons */

.edit-btn {

    border: none;

    background: #e8f3ff;

    color: #1769aa;

    padding: 7px 12px;

    border-radius: 7px;

    margin-right: 7px;

    cursor: pointer;

}


.delete-btn {

    border: none;

    background: #ffe8e8;

    color: #d62828;

    padding: 7px 12px;

    border-radius: 7px;

    cursor: pointer;

}


/* Modal */

.modal-overlay {

    position: fixed;

    inset: 0;

    background: rgba(0,0,0,.45);

    display: flex;

    justify-content: center;

    align-items: center;

    z-index: 2000;

}


.modal-box {

    width: 450px;

    max-width: 90%;

    background: white;

    border-radius: 15px;

    padding: 25px;

}


.modal-header {

    display: flex;

    justify-content: space-between;

    align-items: center;

    margin-bottom: 20px;

}


.modal-header h2 {

    margin: 0;

    color: #123c27;

}


.close-btn {

    border: none;

    background: none;

    font-size: 28px;

    cursor: pointer;

    color: #777;

}


/* Form */

.form-group {

    margin-bottom: 16px;

}


.form-group label {

    display: block;

    margin-bottom: 6px;

    font-weight: 600;

}


.form-group input,

.form-group select {

    width: 100%;

    padding: 11px;

    border: 1px solid #ddd;

    border-radius: 8px;

    outline: none;

}


.form-group input:focus,

.form-group select:focus {

    border-color: #08783a;

}


/* Modal Buttons */

.modal-actions {

    display: flex;

    justify-content: flex-end;

    gap: 10px;

    margin-top: 20px;

}


.cancel-btn {

    border: none;

    padding: 10px 18px;

    border-radius: 8px;

    background: #eee;

    cursor: pointer;

}


.save-btn {

    border: none;

    padding: 10px 18px;

    border-radius: 8px;

    background: #08783a;

    color: white;

    cursor: pointer;

}

.add-staff-btn {
    background: #055225;
    color: white;
    border: none;
    padding: 10px 18px;
    border-radius: 8px;
    cursor: pointer;
    font-size: 15px;
}

.add-staff-btn:hover {
    background: #063f1e;
}

.modal-overlay {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.45);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 2000;
}

.staff-modal {
    width: 420px;
    background: white;
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.2);
}

.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}

.modal-header h2 {
    margin: 0;
    font-size: 22px;
}

.close-btn {
    border: none;
    background: transparent;
    font-size: 28px;
    cursor: pointer;
}

.form-group {
    margin-bottom: 15px;
}

.form-group label {
    display: block;
    margin-bottom: 6px;
    font-weight: 600;
}

.form-group input {
    width: 100%;
    padding: 10px;
    border: 1px solid #ddd;
    border-radius: 7px;
    outline: none;
}

.form-group input:focus {
    border-color: #055225;
}

.modal-actions {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    margin-top: 20px;
}

.cancel-btn,
.save-btn {
    padding: 10px 18px;
    border-radius: 7px;
    border: none;
    cursor: pointer;
}

.cancel-btn {
    background: #eee;
}

.save-btn {
    background: #055225;
    color: white;
}

.form-error {
    color: #dc3545;
    margin-top: 10px;
}

</style>