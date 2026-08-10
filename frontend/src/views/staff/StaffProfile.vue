<script setup>

import { onMounted, ref } from "vue"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

import { useStaffStore } from "@/stores/staff"

const staffStore = useStaffStore()

const isEditing = ref(false)

const form = ref({
    phone_no: "",
    gender: "",
    age: "",
    address: "",
    experience: "",
    email: "",
    password: ""
})


// ================= FETCH PROFILE =================

onMounted(async () => {

    try {

        await staffStore.fetchProfile()

        if (staffStore.profile) {

            form.value = {
                phone_no: staffStore.profile.phone_no || "",
                gender: staffStore.profile.gender || "",
                age: staffStore.profile.age || "",
                address: staffStore.profile.address || "",
                experience: staffStore.profile.experience || "",
                email: staffStore.profile.email || "",
                password: ""
            }

        }

    } catch (error) {

        console.error(
            "Profile Error:",
            error
        )

    }

})


// ================= EDIT =================

const startEditing = () => {

    isEditing.value = true

}


// ================= CANCEL =================

const cancelEditing = () => {

    isEditing.value = false

    if (staffStore.profile) {

        form.value = {
            phone_no: staffStore.profile.phone_no || "",
            gender: staffStore.profile.gender || "",
            age: staffStore.profile.age || "",
            address: staffStore.profile.address || "",
            experience: staffStore.profile.experience || "",
            email: staffStore.profile.email || "",
            password: ""
        }

    }

}


// ================= SAVE =================

const saveProfile = async () => {

    try {

        const updateData = {

            email: form.value.email,
            phone_no: form.value.phone_no,
            gender: form.value.gender,
            age: form.value.age,
            address: form.value.address,
            experience: form.value.experience

        }

        // Password sirf tab bhejna jab user ne enter kiya ho
        if (form.value.password) {

            updateData.password = form.value.password

        }

        await staffStore.updateStaffProfile(
            updateData
        )

        await staffStore.fetchProfile()

        isEditing.value = false

        alert("Profile updated successfully")

    } catch (error) {

        console.error(
            "Update Profile Error:",
            error
        )

    }

}

</script>


<template>

<div class="staff-page">

    <!-- NAVBAR -->

    <Navbar />


    <div class="body">

        <!-- SIDEBAR -->

        <Sidebar />


        <!-- MAIN CONTENT -->

        <main class="staff-content">


            <!-- PAGE HEADER -->

            <div class="page-header">

                <div>

                    <h1>
                        Staff Profile
                    </h1>

                    <p>
                        View and manage your TrekMate staff profile
                    </p>

                </div>


                <!-- EDIT BUTTON -->

                <button
                    v-if="!isEditing"
                    class="edit-btn"
                    @click="startEditing"
                >

                    ✏️ Edit Profile

                </button>

            </div>



            <!-- ERROR -->

            <div
                v-if="staffStore.error"
                class="error-message"
            >

                {{ staffStore.error }}

            </div>



            <!-- LOADING -->

            <div
                v-if="staffStore.loading"
                class="loading-message"
            >

                Loading profile...

            </div>



            <!-- PROFILE -->

            <div
                v-else-if="staffStore.profile?.id"
                class="profile-card"
            >


                <!-- PROFILE HEADER -->

                <div class="profile-header">


                    <!-- AVATAR -->

                    <div class="profile-avatar">

                        {{
                            staffStore.profile.name
                            ? staffStore.profile.name
                                .charAt(0)
                                .toUpperCase()
                            : "S"
                        }}

                    </div>


                    <!-- NAME -->

                    <div class="profile-heading">

                        <h2>
                            {{ staffStore.profile.name }}
                        </h2>

                        <p>
                            TrekMate Staff
                        </p>

                    </div>

                </div>



                <!-- PROFILE DETAILS -->

                <div class="profile-details">


                    <!-- NAME -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Name : </b>
                        </span>

                        <span class="field-value">
                            {{ staffStore.profile.name }}
                        </span>

                    </div>



                    <!-- EMAIL -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Email : </b>
                        </span>

                        <input
                            v-if="isEditing"
                            v-model="form.email"
                            class="profile-input"
                            type="email"
                        />

                        <span
                            v-else
                            class="field-value"
                        >
                            {{ staffStore.profile.email }}
                        </span>

                    </div>



                    <!-- PHONE -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Phone Number : </b>
                        </span>

                        <input
                            v-if="isEditing"
                            v-model="form.phone_no"
                            class="profile-input"
                            type="text"
                        />

                        <span
                            v-else
                            class="field-value"
                        >
                            {{ staffStore.profile.phone_no }}
                        </span>

                    </div>



                    <!-- GENDER -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Gender : </b>
                        </span>

                        <select
                            v-if="isEditing"
                            v-model="form.gender"
                            class="profile-input"
                        >

                            <option value="">
                                Select Gender
                            </option>

                            <option value="male">
                                Male
                            </option>

                            <option value="female">
                                Female
                            </option>

                            <option value="other">
                                Other
                            </option>

                        </select>

                        <span
                            v-else
                            class="field-value"
                        >
                            {{ staffStore.profile.gender || "Not provided" }}
                        </span>

                    </div>



                    <!-- AGE -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Age : </b>
                        </span>

                        <input
                            v-if="isEditing"
                            v-model="form.age"
                            class="profile-input"
                            type="number"
                        />

                        <span
                            v-else
                            class="field-value"
                        >
                            {{ staffStore.profile.age || "Not provided" }}
                        </span>

                    </div>



                    <!-- EXPERIENCE -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Experience : </b>
                        </span>

                        <input
                            v-if="isEditing"
                            v-model="form.experience"
                            class="profile-input"
                            type="text"
                        />

                        <span
                            v-else
                            class="field-value"
                        >
                            {{ staffStore.profile.experience || "Not provided" }}
                        </span>

                    </div>



                    <!-- ADDRESS -->

                    <div class="profile-field full-width">

                        <span class="field-label">
                            <b>Address : </b>
                        </span>

                        <textarea
                            v-if="isEditing"
                            v-model="form.address"
                            class="profile-input"
                            rows="3"
                        ></textarea>

                        <span
                            v-else
                            class="field-value"
                        >
                            {{ staffStore.profile.address || "Not provided" }}
                        </span>

                    </div>



                    <!-- JOINED -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Joined At : </b>
                        </span>

                        <span class="field-value">
                            {{ staffStore.profile.joined_at }}
                        </span>

                    </div>



                    <!-- ROLE -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Role : </b>
                        </span>

                        <span class="field-value role-badge">
                            {{ staffStore.profile.role }}
                        </span>

                    </div>



                    <!-- AVAILABILITY -->

                    <div class="profile-field">

                           
                        <span class="field-label">
                             <b>Availability : </b>

                        </span>

                        <span
                            class="field-value"
                            :class="{
                                available:
                                    staffStore.profile.is_available,
                                unavailable:
                                    !staffStore.profile.is_available
                            }"
                        >

                            {{
                                staffStore.profile.is_available
                                ? "Available"
                                : "Not Available"
                            }}

                        </span>

                    </div>



                    <!-- CREATED -->

                    <div class="profile-field">

                        <span class="field-label">
                            <b>Account Created : </b>
                        </span>

                        <span class="field-value">
                            {{ staffStore.profile.created_at }}
                        </span>

                    </div>


                </div>



                <!-- PASSWORD -->

                <div
                    v-if="isEditing"
                    class="password-section"
                >

                    <label>
                        <b>New Password : </b>
                    </label>

                    <input
                        v-model="form.password"
                        type="password"
                        placeholder="Leave blank to keep current password"
                    />

                </div>



                <!-- ACTION BUTTONS -->

                <div
                    v-if="isEditing"
                    class="profile-actions"
                >

                    <button
                        class="cancel-btn"
                        @click="cancelEditing"
                    >
                        Cancel
                    </button>


                    <button
                        class="save-btn"
                        @click="saveProfile"
                    >
                        Save Changes
                    </button>

                </div>
                <br>
                <br>


                <!-- FOOTER -->

                <div class="profile-footer">

                    <p> <b>
                        This information is associated with your
                        TrekMate staff account.
                        </b>
                    </p>

                </div>


            </div>



            <!-- NO PROFILE -->

            <div
                v-else
                class="empty-message"
            >

                Profile information not available.

            </div>


        </main>

    </div>

</div>

</template>

<style scoped>

.staff-page {
    min-height: 100vh;
    padding-top: 70px;
    background: #f5f7f9;
}


.body {
    display: flex;
    min-height: calc(100vh - 70px);
}


.staff-content {
    flex: 1;
    margin-left: 250px;
    width: calc(100% - 250px);
    padding: 40px 50px;
    box-sizing: border-box;
}



.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0 0 8px;
    color: #123d2a;
    font-size: 32px;
    font-weight: 700;
}

.page-header p {
    margin: 0;
    color: #6b7280;
}


.edit-btn {
    border: none;
    background: #123d2a;
    color: white;
    padding: 12px 20px;
    border-radius: 10px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s;
}

.edit-btn:hover {
    background: #0d2f20;
}


.profile-card {
    background: white;
    border-radius: 18px;
    padding: 35px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
}


.profile-header {
    display: flex;
    align-items: center;
    gap: 18px;
    padding-bottom: 30px;
    margin-bottom: 30px;
    border-bottom: 1px solid #e5e7eb;
}

.profile-avatar {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    background: #e8f5ee;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 32px;
}

.profile-header h2 {
    margin: 0 0 5px;
    color: #1f2937;
}

.profile-header p {
    margin: 0;
    color: #6b7280;
}

.profile-form {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 22px;
}

.form-group {
    display: flex;
    flex-direction: column;
}

.form-group.full-width {
    grid-column: 1 / -1;
}

.form-group label {
    margin-bottom: 8px;
    font-size: 14px;
    font-weight: 600;
    color: #374151;
}

.form-group input,
.form-group select,
.form-group textarea {
    width: 100%;
    padding: 12px 14px;
    border: 1px solid #d1d5db;
    border-radius: 10px;
    font-size: 14px;
    font-family: inherit;
    box-sizing: border-box;
    outline: none;
    background: white;
    color: #374151;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
    border-color: #123d2a;
}

.form-group input:disabled,
.form-group select:disabled,
.form-group textarea:disabled {
    background: #f8fafc;
    color: #6b7280;
    cursor: not-allowed;
}


.profile-actions {
    display: flex;
    justify-content: flex-end;
    gap: 12px;
    margin-top: 30px;
    padding-top: 25px;
    border-top: 1px solid #e5e7eb;
}

.cancel-btn,
.save-btn {
    padding: 11px 20px;
    border-radius: 10px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
}

.cancel-btn {
    background: white;
    color: #374151;
    border: 1px solid #d1d5db;
}

.cancel-btn:hover {
    background: #f3f4f6;
}

.save-btn {
    background: #123d2a;
    color: white;
    border: none;
}

.save-btn:hover {
    background: #0d2f20;
}

.save-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}


.error-message {
    background: #fee2e2;
    color: #991b1b;
    padding: 14px 18px;
    border-radius: 10px;
    margin-bottom: 20px;
}



.loading-message {
    background: white;
    padding: 50px;
    border-radius: 18px;
    text-align: center;
    color: #123d2a;
}


@media (max-width: 900px) {

    .staff-content {
        margin-left: 0;
        width: 100%;
        padding: 25px;
    }

    .profile-form {
        grid-template-columns: 1fr;
    }

    .form-group.full-width {
        grid-column: auto;
    }

}

@media (max-width: 600px) {

    .staff-page {
        padding-top: 60px;
    }

    .staff-content {
        padding: 18px;
    }

    .page-header {
        align-items: flex-start;
        flex-direction: column;
        gap: 15px;
    }

    .profile-card {
        padding: 22px;
    }

}

</style>