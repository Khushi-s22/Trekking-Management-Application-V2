<script setup>

import { ref, onMounted } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";
import { useRouter } from "vue-router";
import { useAdminStore } from "@/stores/admin";

const router = useRouter();
const adminStore = useAdminStore();

const showAddTrek = ref(false);

const successMessage = ref("");
const formError = ref("");
const showEditTrek = ref(false);

const editingTrekId = ref(null);
const showAssignStaff = ref(false);

const assigningTrekId = ref(null);

const selectedStaffId = ref("");

const assignError = ref("");

const trekForm = ref({

    trek_name: "",
    location: "",
    difficulty: "",
    duration: "",
    available_slots: "",
    price: "",
    trek_description: "",
    start_date: "",
    end_date: ""

});

const editTrekForm = ref({
    trek_name: "",
    location: "",
    difficulty: "",
    duration: "",
    available_slots: "",
    price: "",
    trek_description: "",
    start_date: "",
    end_date: "",
    status: "",
    trek_status: ""
});


// ================= FETCH TREKS =================

onMounted(() => {

    adminStore.fetchTreks();
    adminStore.fetchStaff();

});


// ================= SAVE TREK =================

const saveTrek = async () => {

    successMessage.value = "";
    formError.value = "";

    try {

        await adminStore.createTrek({

            trek_name: trekForm.value.trek_name,

            location: trekForm.value.location,

            difficulty: trekForm.value.difficulty,

            duration: trekForm.value.duration,

            available_slots: Number(
                trekForm.value.available_slots
            ),

            price: Number(
                trekForm.value.price
            ),

            trek_description:
                trekForm.value.trek_description,

            start_date:
                trekForm.value.start_date,

            end_date:
                trekForm.value.end_date

        });


        successMessage.value =
            "Trek created successfully!";


        // Clear form

        resetTrekForm();


        // Close modal

        showAddTrek.value = false;


        // Refresh trek list

        await adminStore.fetchTreks();


    } catch (error) {

        console.error(error);

        formError.value = error.message;

    }

};


// ================= RESET FORM =================

const resetTrekForm = () => {

    trekForm.value = {

        trek_name: "",
        location: "",
        difficulty: "",
        duration: "",
        available_slots: "",
        price: "",
        trek_description: "",
        start_date: "",
        end_date: ""

    };

    formError.value = "";
    successMessage.value = "";

};

const deleteTrek = async (trekId) => {

    const confirmDelete = confirm(
        "Are you sure you want to delete this trek?"
    );

    if (!confirmDelete) {
        return;
    }

    try {

        await adminStore.deleteTrek(trekId);

        alert("Trek deleted successfully!");

    } catch (error) {

        alert(error.message);

    }
};

const editTrek = (trek) => {

    editingTrekId.value = trek.trek_id;

    editTrekForm.value = {
        trek_name: trek.trek_name || "",
        location: trek.location || "",
        difficulty: trek.difficulty || "",
        duration: trek.duration || "",
        available_slots: trek.available_slots || "",
        price: trek.price || "",
        trek_description: trek.description || "",
        start_date: trek.start_date || "",
        end_date: trek.end_date || "",
        status: trek.status || "",
        trek_status: trek.trek_status || ""
    };

    showEditTrek.value = true;
};
const saveEditedTrek = async () => {

    formError.value = "";

    try {

        await adminStore.updateTrek(
            editingTrekId.value,
            {
                trek_name: editTrekForm.value.trek_name,
                location: editTrekForm.value.location,
                difficulty: editTrekForm.value.difficulty,
                duration: editTrekForm.value.duration,
                available_slots: Number(
                    editTrekForm.value.available_slots
                ),
                price: Number(
                    editTrekForm.value.price
                ),
                trek_description:
                    editTrekForm.value.trek_description,
                start_date:
                    editTrekForm.value.start_date,
                end_date:
                    editTrekForm.value.end_date,
                status:
                    editTrekForm.value.status,
                trek_status:
                    editTrekForm.value.trek_status
            }
        );

        alert("Trek updated successfully!");

        showEditTrek.value = false;

    } catch (error) {

        console.error(error);

        formError.value = error.message;
    }
};
// ================= ASSIGN STAFF =================

const openAssignStaff = (trek) => {

    assigningTrekId.value = trek.trek_id;

    selectedStaffId.value = trek.staff_id || "";

    assignError.value = "";

    showAssignStaff.value = true;

};


const assignStaff = async () => {

    assignError.value = "";

    if (!selectedStaffId.value) {

        assignError.value =
            "Please select a staff member.";

        return;

    }

    try {

        await adminStore.assignStaff(
            assigningTrekId.value,
            Number(selectedStaffId.value)
        );

        alert("Staff assigned successfully!");

        showAssignStaff.value = false;

        selectedStaffId.value = "";

        assigningTrekId.value = null;

    } catch (error) {

        console.error(error);

        assignError.value =
            error.message;

    }

};

const removeStaff = async () => {

    if (!assigningTrekId.value) {
        return;
    }

    const confirmRemove = confirm(
        "Are you sure you want to remove this staff member?"
    );

    if (!confirmRemove) {
        return;
    }

    try {

        await adminStore.unassignStaff(
            assigningTrekId.value
        );

        alert("Staff removed successfully!");

        showAssignStaff.value = false;

        selectedStaffId.value = "";
        assigningTrekId.value = null;

    } catch (error) {

        console.error(error);

        assignError.value = error.message;
    }
};

</script>

<template>

    <div class="trek-management">


        <!-- ================= NAVBAR ================= -->

        <Navbar />


        <div class="body">


            <!-- ================= SIDEBAR ================= -->

            <Sidebar />


            <!-- ================= MAIN CONTENT ================= -->

            <div class="content">


                <!-- PAGE HEADER -->

                <div class="page-header">

                    <div>

                        <h1>
                            Trek Management
                        </h1>

                        <p>
                            Manage TrekMate trekking packages
                        </p>

                    </div>


                    <!-- ADD TREK BUTTON -->

                    <div class="header-actions">

                        <button
                            class="image-btn"
                            @click="router.push('/admin/trek-images')"
                        >
                            📷 Add Image
                        </button>

                        <button
                            class="add-btn"
                            @click="resetTrekForm(); showAddTrek = true"
                        >
                            + Add Trek
                        </button>

                    </div>

                </div>


                <!-- ================= TREK LIST ================= -->

                <div class="trek-section">

                    <div class="section-header">
                    <div>
                        <h2>
                             All Treks
                        </h2>
                        <p>
                            Manage TrekMate trekking packages
                        </p>
                    </div>
                    </div>

                </div>

                <div
                    v-if="adminStore.loading"
                    class="loading"
                >
                    Loading treks...
                </div>

                <div
                    v-else-if="adminStore.error"
                    class="error"
                >
                    {{ adminStore.error }}
                </div>

                <div
                    v-else
                    class="table-container"
                >
                <table class="trek-table">
                    <thead>

                            <tr>

                                <th>
                                    Trek Name
                                </th>

                                <th>
                                    Location
                                </th>

                                <th>
                                    Difficulty
                                </th>

                                <th>
                                    Duration
                                </th>

                                <th>
                                    Slots
                                </th>

                                <th>
                                    Price
                                </th>

                                <th>
                                    Start Date
                                </th>

                                <th>
                                    End Date
                                </th>

                                <th>
                                    Status
                                </th>

                                <th>
                                    Actions
                                </th>

                            </tr>

                        </thead>
                        <tbody>

                            <tr
                                v-for="trek in adminStore.treks"
                                :key="trek.trek_id"
                            >

                                <!-- Trek Name -->

                                <td>
                                    {{ trek.trek_name }}
                                </td>


                                <!-- Location -->

                                <td>
                                    {{ trek.location }}
                                </td>


                                <!-- Difficulty -->

                                <td>
                                    {{ trek.difficulty }}
                                </td>


                                <!-- Duration -->

                                <td>
                                    {{ trek.duration }}
                                </td>


                                <!-- Slots -->

                                <td>
                                    {{ trek.available_slots }}
                                </td>


                                <!-- Price -->

                                <td>
                                    ₹{{ trek.price }}
                                </td>


                                <!-- Start Date -->

                                <td>
                                    {{ trek.start_date }}
                                </td>


                                <!-- End Date -->

                                <td>
                                    {{ trek.end_date }}
                                </td>


                                <!-- Status -->

                                <td>

                                    <span class="status">
                                        {{ trek.trek_status }}
                                    </span>

                                </td>


                                <!-- Actions -->

                                <td>

                                    <button
                                        class="edit-btn"
                                        @click="editTrek(trek)"
                                    >
                                        Edit
                                    </button>


                                    <button
                                        class="delete-btn"
                                        @click="deleteTrek(trek.trek_id)"
                                    >
                                        Delete
                                    </button>

                                    <button
                                    class="btn btn-primary btn-sm"
                                    @click="openAssignStaff(trek)"
                                    >
                                         Assign Staff
                                    </button>

                                </td>

                            </tr>

                        </tbody>

                </table>

                </div>

            </div>

        </div>


        <!-- ================================================= -->
        <!--                  ADD TREK MODAL                   -->
        <!-- ================================================= -->

        <div
            v-if="showAddTrek"
            class="modal-overlay"
        >


            <div class="trek-modal">


                <!-- MODAL HEADER -->

                <div class="modal-header">

                    <h2>
                        Add New Trek
                    </h2>


                    <button
                        class="close-btn"
                        @click="showAddTrek = false"
                    >
                        ×
                    </button>

                </div>


                <!-- TREK NAME -->

                <div class="form-group">

                    <label>
                        Trek Name
                    </label>


                    <input
                        type="text"
                        v-model="trekForm.trek_name"
                        placeholder="Enter trek name"
                    >

                </div>


                <!-- DESCRIPTION -->

                <div class="form-group">

                    <label>
                        Description
                    </label>


                    <textarea
                        v-model="trekForm.trek_description"
                        placeholder="Enter trek description"
                    ></textarea>

                </div>


                <!-- LOCATION -->

                <div class="form-group">

                    <label>
                        Location
                    </label>


                    <input
                        type="text"
                        v-model="trekForm.location"
                        placeholder="Enter location"
                    >

                </div>



                <!--  Difficulty -->

                <div class="form-group">

                    <label>Difficulty</label>

                        <select v-model="trekForm.difficulty">

                            <option value="">
                                Select difficulty
                            </option>

                            <option value="Easy">
                                Easy
                            </option>

                            <option value="Moderate">
                                Moderate
                            </option>

                            <option value="Hard">
                                Hard
                            </option>

                        </select>

                </div>


                <!--  Duration -->

                <div class="form-group">

                    <label>Duration</label>

                        <input
                        type="text"
                        v-model="trekForm.duration"
                        placeholder="e.g. 5 Days"
                        >

                </div>


                <!--  Available Slots -->

                <div class="form-group">

                    <label>Available Slots</label>

                    <input
                    type="number"
                    v-model="trekForm.available_slots"
                    placeholder="Enter available slots"
                    >

                    </div>


                <!-- PRICE  -->

                <div class="form-row">


                    <div class="form-group">

                        <label>
                            Price
                        </label>


                        <input
                            type="number"
                            v-model="trekForm.price"
                            placeholder="Enter price"
                        >

                    </div>



                </div>


                <!-- START DATE + END DATE -->

                <div class="form-row">


                    <div class="form-group">

                        <label>
                            Start Date
                        </label>


                        <input
                            type="date"
                            v-model="trekForm.start_date"
                        >

                    </div>


                    <div class="form-group">

                        <label>
                            End Date
                        </label>


                        <input
                            type="date"
                            v-model="trekForm.end_date"
                        >

                    </div>


                </div>


                <!-- MODAL BUTTONS -->
                <p
                v-if="formError"
                class="form-error"
                >
                    {{ formError }}
                </p>

                <p
                v-if="successMessage"
                class="success-message"
                >
                    {{ successMessage }}
                </p>

                <div class="modal-actions">


                    <button
                        type="button"
                        class="cancel-btn"
                        @click="showAddTrek = false"
                    >
                        Cancel
                    </button>


                    <button
                        class="save-btn"
                        @click="saveTrek"
                    >
                        Save Trek
                    </button>


                </div>


            </div>

        </div>

        <!-- ================================================= -->
<!--                  EDIT TREK MODAL                  -->
<!-- ================================================= -->

<div
    v-if="showEditTrek"
    class="modal-overlay"
>

    <div class="trek-modal">

        <!-- HEADER -->

        <div class="modal-header">

            <h2>
                Edit Trek
            </h2>

            <button
                class="close-btn"
                @click="showEditTrek = false"
            >
                ×
            </button>

        </div>


        <!-- TREK NAME -->

        <div class="form-group">

            <label>
                Trek Name
            </label>

            <input
                type="text"
                v-model="editTrekForm.trek_name"
                placeholder="Enter trek name"
            >

        </div>


        <!-- DESCRIPTION -->

        <div class="form-group">

            <label>
                Description
            </label>

            <textarea
                v-model="editTrekForm.trek_description"
                placeholder="Enter trek description"
            ></textarea>

        </div>


        <!-- LOCATION -->

        <div class="form-group">

            <label>
                Location
            </label>

            <input
                type="text"
                v-model="editTrekForm.location"
                placeholder="Enter location"
            >

        </div>


        <!-- DIFFICULTY -->

        <div class="form-group">

            <label>
                Difficulty
            </label>

            <select
                v-model="editTrekForm.difficulty"
            >

                <option value="">
                    Select difficulty
                </option>

                <option value="Easy">
                    Easy
                </option>

                <option value="Moderate">
                    Moderate
                </option>

                <option value="Hard">
                    Hard
                </option>

            </select>

        </div>


        <!-- DURATION -->

        <div class="form-group">

            <label>
                Duration
            </label>

            <input
                type="text"
                v-model="editTrekForm.duration"
                placeholder="e.g. 5 Days"
            >

        </div>


        <!-- AVAILABLE SLOTS -->

        <div class="form-group">

            <label>
                Available Slots
            </label>

            <input
                type="number"
                v-model="editTrekForm.available_slots"
                placeholder="Enter available slots"
            >

        </div>


        <!-- PRICE -->

        <div class="form-group">

            <label>
                Price
            </label>

            <input
                type="number"
                v-model="editTrekForm.price"
                placeholder="Enter price"
            >

        </div>


        <!-- START + END DATE -->

        <div class="form-row">

            <div class="form-group">

                <label>
                    Start Date
                </label>

                <input
                    type="date"
                    v-model="editTrekForm.start_date"
                >

            </div>


            <div class="form-group">

                <label>
                    End Date
                </label>

                <input
                    type="date"
                    v-model="editTrekForm.end_date"
                >

            </div>

        </div>


        <!-- STATUS -->

        <div class="form-group">

            <label>
                Status
            </label>

            <select
                v-model="editTrekForm.status"
            >

                <option value="open">
                    Open
                </option>

                <option value="closed">
                    Closed
                </option>

            </select>

        </div>


        <!-- TREK STATUS -->

        <div class="form-group">

            <label>
                Trek Status
            </label>

            <select
                v-model="editTrekForm.trek_status"
            >

                <option value="upcoming">
                    Upcoming
                </option>

                <option value="ongoing">
                    Ongoing
                </option>

                <option value="completed">
                    Completed
                </option>

            </select>

        </div>


        <!-- ERROR -->

        <p
            v-if="formError"
            class="form-error"
        >
            {{ formError }}
        </p>


        <!-- BUTTONS -->

        <div class="modal-actions">

            <button
                class="cancel-btn"
                @click="showEditTrek = false"
            >
                Cancel
            </button>


            <button
                class="save-btn"
                @click="saveEditedTrek"
            >
                Update Trek
            </button>

        </div>

    </div>

</div>
<!-- ================= ASSIGN STAFF MODAL ================= -->

<div
    v-if="showAssignStaff"
    class="modal-overlay"
>

    <div class="trek-modal assign-modal">

        <!-- HEADER -->

        <div class="modal-header">

            <h2>
                Assign Staff
            </h2>

            <button
                type="button"
                class="close-btn"
                @click="showAssignStaff = false"
            >
                ×
            </button>

        </div>


        <!-- STAFF SELECT -->

        <div class="form-group">

            <label>
                Select Staff
            </label>

            <select
                v-model="selectedStaffId"
            >

                <option value="">
                    Select a staff member
                </option>

                <option
                    v-for="staff in adminStore.staff"
                    :key="staff.staff_id"
                    :value="staff.staff_id"
                >
                    {{ staff.staff_name }}
                </option>

            </select>

        </div>


        <!-- ERROR -->

        <p
            v-if="assignError"
            class="form-error"
        >
            {{ assignError }}
        </p>


        <!-- BUTTONS -->

        <div class="modal-actions">

            <button
                type="button"
                class="btn btn-danger"
                @click="removeStaff"
            >
                Remove Staff
            </button>

            <button
                type="button"
                class="cancel-btn"
                @click="showAssignStaff = false"
            >
                Cancel
            </button>

            <button
                class="save-btn"
                @click="assignStaff"
            >
                Assign Staff
            </button>

        </div>

    </div>

</div>


    </div>

</template>


<style scoped>

.trek-management {

    min-height: 100vh;

}


.body {

    display: flex;

}


.content {

    margin-left: 250px;

    padding: 100px 30px 30px;

    width: calc(100% - 250px);

    min-height: 100vh;

}


.page-header {

    display: flex;

    justify-content: space-between;

    align-items: center;

    margin-bottom: 30px;

}


.page-header h1 {

    margin: 0;

    font-size: 30px;

}


.page-header p {

    margin-top: 8px;

    color: #666;

}


.add-btn {

    padding: 12px 20px;

    border: none;

    border-radius: 8px;

    background: #055225;

    color: white;

    font-size: 15px;

    cursor: pointer;

}


.add-btn:hover {

    background: #073d1d;

}


.trek-section {

    background: white;

    padding: 25px;

    border-radius: 12px;

    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);

}


.trek-section h2 {

    margin-bottom: 20px;

}


.no-data {

    text-align: center;

    padding: 40px;

    color: #777;

}



.modal-overlay {

    position: fixed;

    inset: 0;

    background: rgba(0, 0, 0, 0.5);

    display: flex;

    justify-content: center;

    align-items: center;

    z-index: 1000;

}


.trek-modal {

    width: 600px;

    max-height: 90vh;

    overflow-y: auto;

    background: white;

    border-radius: 12px;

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

}


.close-btn {

    border: none;

    background: none;

    font-size: 28px;

    cursor: pointer;

}


.form-group {

    margin-bottom: 15px;

    flex: 1;

}


.form-group label {

    display: block;

    margin-bottom: 6px;

    font-weight: 600;

}


.form-group input,
.form-group textarea {

    width: 100%;

    padding: 11px;

    border: 1px solid #ddd;

    border-radius: 7px;

    font-size: 14px;

}


.form-group textarea {

    min-height: 80px;

    resize: vertical;

}


.form-row {

    display: flex;

    gap: 15px;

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

    border: none;

    border-radius: 7px;

    cursor: pointer;

}


.cancel-btn {

    background: #eee;

}


.save-btn {

    background: #055225;

    color: white;

}


.treks-section {
    margin-top: 30px;
    background: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
}


.section-header {
    margin-bottom: 20px;
}

.section-header h2 {
    margin: 0;
    font-size: 24px;
    color: #063f1e;
}

.section-header p {
    margin: 6px 0 0;
    color: #777;
    font-size: 14px;
}



.table-container {
    width: 100%;
    overflow-x: auto;
}



.trek-table {
    width: 100%;
    min-width: 1000px;
    border-collapse: collapse;
    font-size: 14px;
}


.trek-table thead {
    background: #055225;
    color: white;
}

.trek-table th {
    padding: 14px 12px;
    text-align: left;
    font-weight: 600;
    white-space: nowrap;
}


.trek-table td {
    padding: 14px 12px;
    border-bottom: 1px solid #e5e7eb;
    color: #333;
    white-space: nowrap;
}

.trek-table tbody tr:hover {
    background: #f0fdf4;
}



.status {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 20px;
    background: #dcfce7;
    color: #166534;
    font-size: 12px;
    font-weight: 600;
    text-transform: capitalize;
}


.edit-btn,
.delete-btn {
    border: none;
    padding: 8px 12px;
    border-radius: 7px;
    cursor: pointer;
    font-size: 13px;
    margin-right: 6px;
}


/* EDIT */

.edit-btn {
    background: #e8f5e9;
    color: #166534;
}

.edit-btn:hover {
    background: #d1fae5;
}


/* DELETE */

.delete-btn {
    background: #fee2e2;
    color: #b91c1c;
}

.delete-btn:hover {
    background: #fecaca;
}



.no-data {
    text-align: center;
    padding: 40px;
    color: #777;
    font-size: 16px;
}



.loading {
    text-align: center;
    padding: 30px;
    color: #055225;
    font-weight: 500;
}

.header-actions {
    display: flex;
    align-items: center;
    gap: 12px;
}

.image-btn {
    border: none;
    padding: 11px 18px;
    border-radius: 8px;
    background: #2563eb;
    color: white;
    font-size: 14px;
    cursor: pointer;
    transition: 0.2s;
}

.image-btn:hover {
    background: #1d4ed8;
}


.assign-modal {
    width: 480px;
    max-width: 95%;
    background: white;
    border-radius: 18px;
    padding: 28px;
    box-shadow: 0 15px 45px rgba(0, 0, 0, 0.2);
}


/* HEADER */

.assign-modal .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.assign-modal .modal-header h2 {
    margin: 0;
    font-size: 24px;
    color: #123b2a;
}


/* CLOSE BUTTON */

.assign-modal .close-btn {
    width: 35px;
    height: 35px;

    border: none;
    border-radius: 50%;

    background: #f1f3f2;
    color: #333;

    font-size: 22px;
    cursor: pointer;
}

.assign-modal .close-btn:hover {
    background: #e5e7eb;
}


/* STAFF SELECT */

.assign-modal .form-group {
    margin-bottom: 20px;
}

.assign-modal .form-group label {
    display: block;

    margin-bottom: 8px;

    font-size: 14px;
    font-weight: 600;

    color: #333;
}

.assign-modal .form-group select {
    width: 100%;
    box-sizing: border-box;

    padding: 12px 14px;

    border: 1px solid #d5d9d7;
    border-radius: 9px;

    background: white;

    font-size: 14px;
    color: #333;

    outline: none;

    cursor: pointer;
}

.assign-modal .form-group select:focus {
    border-color: #075c2e;

    box-shadow:
        0 0 0 3px rgba(7, 92, 46, 0.10);
}


/* ERROR */

.assign-modal .form-error {
    margin: 12px 0;

    padding: 10px 12px;

    border-radius: 8px;

    background: #fee2e2;
    color: #b91c1c;

    font-size: 14px;
}


/* BUTTONS */

.assign-modal .modal-actions {
    display: flex;
    justify-content: flex-end;

    gap: 10px;

    margin-top: 25px;
}

.assign-modal .cancel-btn,
.assign-modal .save-btn {
    padding: 11px 18px;

    border: none;
    border-radius: 8px;

    font-size: 14px;
    font-weight: 600;

    cursor: pointer;
}


/* CANCEL */

.assign-modal .cancel-btn {
    background: #e5e7eb;
    color: #333;
}

.assign-modal .cancel-btn:hover {
    background: #d1d5db;
}


/* ASSIGN STAFF */

.assign-modal .save-btn {
    background: #075c2e;
    color: white;
}

.assign-modal .save-btn:hover {
    background: #064b25;
}

</style>