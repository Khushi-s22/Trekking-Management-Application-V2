<script setup>

import { ref, onMounted } from "vue"
import { apiRequest } from "@/services/api"
import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"

// ================= PROFILE =================

const profile = ref(null)


// ================= FORM =================

const form = ref({
    name: "",
    email: "",
    phone_no: "",
    gender: "",
    age: "",
    address: ""
})


// ================= STATES =================

const loading = ref(false)
const saving = ref(false)

const error = ref("")
const success = ref("")

const editMode = ref(false)


// ================= FETCH PROFILE =================

const fetchProfile = async () => {

    try {

        loading.value = true
        error.value = ""

        const response = await apiRequest(
            "/api/profile",
            "GET",
            null,
            true
        )

        console.log(
            "Profile Response:",
            response
        )

        profile.value = response.profile

        if (profile.value) {

            form.value = {
                name:
                    profile.value.name ||
                    profile.value.trekker_name ||
                    "",

                email:
                    profile.value.email ||
                    "",

                phone_no:
                    profile.value.phone_no ||
                    "",

                gender:
                    profile.value.gender ||
                    "",

                age:
                    profile.value.age ||
                    "",

                address:
                    profile.value.address ||
                    ""
            }

        }

    } catch (err) {

        console.error(
            "Profile Error:",
            err
        )

        error.value =
            err.message ||
            "Failed to load profile"

    } finally {

        loading.value = false

    }

}


// ================= UPDATE PROFILE =================

const updateProfile = async () => {

    try {

        saving.value = true
        error.value = ""
        success.value = ""

        const response = await apiRequest(

            "/api/trekker/update-profile",

            "PUT",

            {
                trekker_name: form.value.name,
                phone_no: form.value.phone_no,
                gender: form.value.gender,
                age: form.value.age,
                address: form.value.address
            },

            true
        )

        console.log(
            "Update Profile Response:",
            response
        )

        success.value =
            response.message ||
            "Profile updated successfully"

        editMode.value = false

        await fetchProfile()

    } catch (err) {

        console.error(
            "Update Profile Error:",
            err
        )

        error.value =
            err.message ||
            "Failed to update profile"

    } finally {

        saving.value = false

    }

}


// ================= CANCEL EDIT =================

const cancelEdit = () => {

    editMode.value = false

    if (profile.value) {

        form.value = {

            name:
                profile.value.name ||
                profile.value.trekker_name ||
                "",

            email:
                profile.value.email ||
                "",

            phone_no:
                profile.value.phone_no ||
                "",

            gender:
                profile.value.gender ||
                "",

            age:
                profile.value.age ||
                "",

            address:
                profile.value.address ||
                ""
        }

    }

    error.value = ""
    success.value = ""

}


// ================= LOAD PROFILE =================

onMounted(() => {

    fetchProfile()

})

</script>

<template>

    <div class="profile-page">

        <Navbar />

        <div class="body">

            <Sidebar />

            <main class="profile-content">

                <!-- HEADER -->

                <div class="page-header">

                    <div>

                        <h1>
                            My Profile
                        </h1>

                        <p>
                            View and manage your personal information
                        </p>

                    </div>


                    <button
                        v-if="!editMode"
                        class="edit-btn"
                        @click="editMode = true"
                    >
                        ✏️ Edit Profile
                    </button>

                </div>


                <!-- LOADING -->

                <div
                    v-if="loading"
                    class="loading-message"
                >
                    Loading profile...
                </div>


                <!-- ERROR -->

                <div
                    v-else-if="error"
                    class="error-message"
                >
                    {{ error }}
                </div>


                <!-- PROFILE -->

                <div
                    v-else-if="profile"
                    class="profile-card"
                >

                    <!-- PROFILE HEADER -->

                    <div class="profile-header">

                        <div class="profile-avatar">
                            👤
                        </div>

                        <div>

                            <h2>
                                {{
                                    profile.trekker_name ||
                                    profile.name ||
                                    "Trekker"
                                }}
                            </h2>

                            <p>
                                Trekker Account
                            </p>

                        </div>

                    </div>


                    <!-- SUCCESS -->

                    <div
                        v-if="success"
                        class="success-message"
                    >
                        {{ success }}
                    </div>


                    <!-- EDIT FORM -->

                    <form
                        v-if="editMode"
                        @submit.prevent="updateProfile"
                        class="profile-form"
                    >

                        <div class="form-group">

                            <label>
                                Name
                            </label>

                            <input
                                v-model="form.name"
                                type="text"
                                placeholder="Enter your name"
                            />

                        </div>


                        <div class="form-group">

                            <label>
                                Email
                            </label>

                            <input
                                v-model="form.email"
                                type="email"
                                disabled
                            />

                        </div>


                        <div class="form-group">

                            <label>
                                Phone Number
                            </label>

                            <input
                                v-model="form.phone_no"
                                type="text"
                                placeholder="Enter phone number"
                            />

                        </div>


                        <div class="form-group">

                            <label>
                                Gender
                            </label>

                            <select
                                v-model="form.gender"
                            >

                                <option value="">
                                    Select Gender
                                </option>

                                <option value="female">
                                    Female
                                </option>

                                <option value="male">
                                    Male
                                </option>

                                <option value="other">
                                    Other
                                </option>

                            </select>

                        </div>


                        <div class="form-group">

                            <label>
                                Age
                            </label>

                            <input
                                v-model="form.age"
                                type="number"
                                placeholder="Enter age"
                            />

                        </div>


                        <div class="form-group full-width">

                            <label>
                                Address
                            </label>

                            <textarea
                                v-model="form.address"
                                rows="3"
                                placeholder="Enter your address"
                            ></textarea>

                        </div>


                        <!-- FORM ACTIONS -->

                        <div class="form-actions">

                            <button
                                type="submit"
                                class="save-btn"
                                :disabled="saving"
                            >

                                {{
                                    saving
                                        ? "Saving..."
                                        : "💾 Save Changes"
                                }}

                            </button>


                            <button
                                type="button"
                                class="cancel-btn"
                                @click="cancelEdit"
                                :disabled="saving"
                            >

                                Cancel

                            </button>

                        </div>

                    </form>


                    <!-- VIEW PROFILE -->

                    <div
                        v-else
                        class="profile-details"
                    >

                        <div class="detail-box">

                            <span>
                                👤 Full Name
                            </span>

                            <strong>
                                {{
                                    profile.trekker_name ||
                                    profile.name ||
                                    "Not provided"
                                }}
                            </strong>

                        </div>


                        <div class="detail-box">

                            <span>
                                📧 Email
                            </span>

                            <strong>
                                {{
                                    profile.email ||
                                    "Not provided"
                                }}
                            </strong>

                        </div>


                        <div class="detail-box">

                            <span>
                                📱 Phone Number
                            </span>

                            <strong>
                                {{
                                    profile.phone_no ||
                                    "Not provided"
                                }}
                            </strong>

                        </div>


                        <div class="detail-box">

                            <span>
                                ⚧ Gender
                            </span>

                            <strong>
                                {{
                                    profile.gender ||
                                    "Not provided"
                                }}
                            </strong>

                        </div>


                        <div class="detail-box">

                            <span>
                                🎂 Age
                            </span>

                            <strong>
                                {{
                                    profile.age ||
                                    "Not provided"
                                }}
                            </strong>

                        </div>


                        <div class="detail-box full-width">

                            <span>
                                📍 Address
                            </span>

                            <strong>
                                {{
                                    profile.address ||
                                    "Not provided"
                                }}
                            </strong>

                        </div>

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


.profile-page {
    min-height: 100vh;
    background: var(--bg-color, #f5f7fb);
}

.body {
    display: flex;
    min-height: calc(100vh - 70px);
}

.profile-content {
    flex: 1;
    padding: 35px;
    margin-left: 250px;
    padding-top: 105px;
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
    font-weight: 700;
}

.page-header p {
    margin-top: 7px;
    color: #777;
}


.edit-btn {
    border: none;
    padding: 11px 20px;
    border-radius: 8px;
    background: #2563eb;
    color: white;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
}

.edit-btn:hover {
    opacity: 0.9;
}


.profile-card {
    max-width: 900px;
    background: white;
    border-radius: 16px;
    padding: 30px;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08);
}


.profile-header {
    display: flex;
    align-items: center;
    gap: 20px;
    padding-bottom: 25px;
    border-bottom: 1px solid #e5e7eb;
    margin-bottom: 25px;
}

.profile-avatar {
    width: 75px;
    height: 75px;
    border-radius: 50%;
    background: #e8f0ff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 35px;
}

.profile-header h2 {
    margin: 0;
    font-size: 24px;
}

.profile-header p {
    margin: 6px 0 0;
    color: #777;
}


.profile-details {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
}

.detail-box {
    padding: 18px;
    background: #f8fafc;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}

.detail-box span {
    display: block;
    color: #6b7280;
    font-size: 13px;
    margin-bottom: 7px;
}

.detail-box strong {
    font-size: 15px;
    color: #1f2937;
}

.full-width {
    grid-column: 1 / -1;
}


.profile-form {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
}

.form-group {
    display: flex;
    flex-direction: column;
}

.form-group label {
    margin-bottom: 7px;
    font-size: 14px;
    font-weight: 600;
    color: #374151;
}

.form-group input,
.form-group select,
.form-group textarea {
    width: 100%;
    box-sizing: border-box;
    padding: 11px 13px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    font-size: 14px;
    outline: none;
    background: white;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
    border-color: #2563eb;
}

.form-group input:disabled {
    background: #f3f4f6;
    cursor: not-allowed;
}

.form-group textarea {
    resize: vertical;
}



.form-actions {
    grid-column: 1 / -1;
    display: flex;
    gap: 12px;
    margin-top: 10px;
}

.save-btn,
.cancel-btn {
    padding: 11px 22px;
    border-radius: 8px;
    border: none;
    font-weight: 600;
    cursor: pointer;
}

.save-btn {
    background: #2563eb;
    color: white;
}

.cancel-btn {
    background: #e5e7eb;
    color: #374151;
}

.save-btn:disabled,
.cancel-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}


.loading-message,
.empty-message {
    padding: 30px;
    text-align: center;
    color: #6b7280;
}

.error-message {
    padding: 14px 18px;
    border-radius: 8px;
    background: #fee2e2;
    color: #b91c1c;
    margin-bottom: 20px;
}

.success-message {
    padding: 14px 18px;
    border-radius: 8px;
    background: #dcfce7;
    color: #15803d;
    margin-bottom: 20px;
}


.dark .profile-page {
    background: #111827;
}

.dark .profile-card {
    background: #1f2937;
}

.dark .page-header h1,
.dark .profile-header h2 {
    color: white;
}

.dark .page-header p,
.dark .profile-header p {
    color: #9ca3af;
}

.dark .profile-header {
    border-color: #374151;
}

.dark .detail-box {
    background: #111827;
    border-color: #374151;
}

.dark .detail-box strong {
    color: #f9fafb;
}

.dark .form-group label {
    color: #d1d5db;
}

.dark .form-group input,
.dark .form-group select,
.dark .form-group textarea {
    background: #111827;
    border-color: #4b5563;
    color: white;
}

.dark .form-group input:disabled {
    background: #374151;
}
</style>