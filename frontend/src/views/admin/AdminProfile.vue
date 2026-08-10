<script setup>

import { ref, onMounted } from "vue";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { apiRequest } from "@/services/api";


// ================= PROFILE =================

const profile = ref({});


// ================= STATUS =================

const loading = ref(false);
const error = ref("");


// ================= FETCH PROFILE =================

const fetchProfile = async () => {

    loading.value = true;
    error.value = "";

    try {

        const data = await apiRequest(
            "/api/profile"
        );

        console.log(
            "Profile API Response:",
            data
        );

        profile.value = data.profile || {};

    } catch (err) {

        console.error(
            "Profile API Error:",
            err
        );

        error.value = err.message;

    } finally {

        loading.value = false;

    }

};


// ================= PAGE LOAD =================

onMounted(() => {

    fetchProfile();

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
                            Admin Profile
                        </h1>

                        <p>
                            View your TrekMate administrator profile
                        </p>

                    </div>

                </div>



                <!-- ERROR -->

                <div
                    v-if="error"
                    class="error-message"
                >

                    {{ error }}

                </div>



                <!-- LOADING -->

                <div
                    v-if="loading"
                    class="loading-message"
                >

                    Loading profile...

                </div>



                <!-- PROFILE -->

                <div
                    v-else-if="profile.id"
                    class="profile-card"
                >


                    <!-- PROFILE HEADER -->

                    <div class="profile-header">


                        <!-- AVATAR -->

                        <div class="profile-avatar">

                            {{ profile.name
                                ? profile.name.charAt(0).toUpperCase()
                                : "A"
                            }}

                        </div>


                        <!-- NAME -->

                        <div class="profile-heading">

                            <h2>
                                {{ profile.name }}
                            </h2>

                            <p>
                                Administrator
                            </p>

                        </div>


                    </div>



                    <!-- PROFILE DETAILS -->

                    <div class="profile-details">


                        <!-- NAME -->

                        <div class="profile-field">

                            <span class="field-label">
                                Name
                            </span>

                            <span class="field-value">
                                {{ profile.name }}
                            </span>

                        </div>



                        <!-- EMAIL -->

                        <div class="profile-field">

                            <span class="field-label">
                                Email
                            </span>

                            <span class="field-value">
                                {{ profile.email }}
                            </span>

                        </div>



                        <!-- ROLE -->

                        <div class="profile-field">

                            <span class="field-label">
                                Role
                            </span>

                            <span class="field-value role-badge">
                                {{ profile.role }}
                            </span>

                        </div>



                        <!-- CREATED -->

                        <div class="profile-field">

                            <span class="field-label">
                                Account Created
                            </span>

                            <span class="field-value">
                                {{ profile.created_at }}
                            </span>

                        </div>


                    </div>



                    <!-- PROFILE FOOTER -->

                    <div class="profile-footer">

                        <p>
                            This information is associated with your
                            TrekMate administrator account.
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
    font-size: 17px;
    color: #6b7280;
}


.error-message {
    padding: 15px 18px;
    margin-bottom: 20px;
    border-radius: 10px;
    background: #fee2e2;
    color: #b91c1c;
    font-size: 14px;
}


.loading-message {
    padding: 50px;
    text-align: center;
    color: #6b7280;
    font-size: 17px;
}


.profile-card {
    max-width: 850px;
    background: white;
    border-radius: 22px;
    padding: 35px;
    box-shadow: 0 6px 25px rgba(0, 0, 0, 0.06);
}


 

.profile-header {
    display: flex;
    align-items: center;
    gap: 22px;
    padding-bottom: 30px;
    border-bottom: 1px solid #e5e7eb;
}



.profile-avatar {
    width: 85px;
    height: 85px;
    border-radius: 50%;
    background: #075f2f;
    color: white;

    display: flex;
    align-items: center;
    justify-content: center;

    font-size: 34px;
    font-weight: 600;

    flex-shrink: 0;
}


.profile-heading h2 {
    margin: 0;
    font-size: 28px;
    font-weight: 600;
    color: #123d27;
}

.profile-heading p {
    margin: 7px 0 0;
    color: #6b7280;
    font-size: 15px;
}




.profile-details {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
    padding: 30px 0;
}



.profile-field {
    display: flex;
    flex-direction: column;
    gap: 8px;

    padding: 18px;
    border-radius: 12px;
    background: #f8faf9;
}




.field-label {
    font-size: 13px;
    font-weight: 600;
    color: #6b7280;
}



.field-value {
    font-size: 16px;
    font-weight: 500;
    color: #123d27;
    word-break: break-word;
}


.role-badge {
    width: fit-content;

    padding: 6px 13px;
    border-radius: 20px;

    background: #dcfce7;
    color: #166534;

    font-size: 13px;
    font-weight: 600;
}


.profile-footer {
    padding-top: 20px;
    border-top: 1px solid #e5e7eb;
}

.profile-footer p {
    margin: 0;
    color: #6b7280;
    font-size: 14px;
}




.empty-message {
    max-width: 850px;
    min-height: 250px;

    background: white;
    border-radius: 20px;

    display: flex;
    align-items: center;
    justify-content: center;

    color: #6b7280;
    font-size: 17px;

    box-shadow: 0 6px 25px rgba(0, 0, 0, 0.05);
}



@media (max-width: 1000px) {

    .admin-content {
        margin-left: 280px;
        padding: 105px 25px 30px;
    }

    .profile-details {
        grid-template-columns: 1fr;
    }

}


@media (max-width: 700px) {

    .admin-content {
        margin-left: 0;
        padding: 100px 15px 25px;
    }

    .profile-card {
        padding: 25px;
    }

    .profile-header {
        gap: 15px;
    }

    .profile-avatar {
        width: 65px;
        height: 65px;
        font-size: 27px;
    }

    .profile-heading h2 {
        font-size: 23px;
    }

    .page-header h1 {
        font-size: 30px;
    }

}

</style>