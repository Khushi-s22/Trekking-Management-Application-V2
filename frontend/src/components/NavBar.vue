<script setup>

import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();

const authStore = useAuthStore();

const showNotifications = ref(false);

onMounted(async () => {

    await authStore.fetchProfile();

    await authStore.fetchNotifications();

});

function toggleNotifications() {

    showNotifications.value = !showNotifications.value;

}

async function readNotification(id) {

    await authStore.markNotificationRead(id);

}

async function logout() {

    await authStore.logout();

    router.push("/login");

}

function searchTreks(event) {

    authStore.setSearch(event.target.value);

}

const goToNotifications = () => {

    if (authStore.role === "trekker") {

        router.push("/trekker/notifications")

    }

    else if (authStore.role === "staff") {

        router.push("/staff/notifications")

    }

}

</script>

<template>

    <nav class="navbar navbar-expand-lg bg-white shadow-sm px-4">


        <!-- Search -->

        <div class="search-box">

            <input

                type="text"

                class="form-control"

                placeholder="Search..."

                :value="authStore.search"

                @input="searchTreks"

            >

        </div>


        <div class="ms-auto d-flex align-items-center gap-3">

            <!-- Notifications -->

            <div class="position-relative">

                <button

                    class="btn btn-light"

                    @click="goToNotifications"

                >

                    🔔

                    <span

                        v-if="authStore.unreadCount > 0"

                        class="badge bg-danger rounded-pill"

                    >

                        {{ authStore.unreadCount }}

                    </span>

                </button>

                <!-- Notification Dropdown -->

                <div

                    v-if="showNotifications"

                    class="notification-dropdown shadow"

                >

                    <h6 class="fw-bold mb-3">

                        Notifications

                    </h6>

                    <div

                        v-if="authStore.notifications.length === 0"

                        class="text-center text-muted"

                    >

                        No Notifications

                    </div>

                    <div

                        v-for="notification in authStore.notifications"

                        :key="notification.notification_id"

                        class="notification-item"

                        @click="readNotification(notification.notification_id)"

                    >

                        <p class="mb-1">

                            {{ notification.message }}

                        </p>

                        <small class="text-muted">

                            {{ notification.created_at }}

                        </small>

                    </div>

                </div>

            </div>

            <!-- Username -->

            <div class="fw-semibold">

                👤 {{ authStore.userName }}

            </div>

            <!-- Logout -->

            <button

                class="btn btn-danger"

                @click="logout"

            >

                Logout

            </button>

        </div>

    </nav>

</template>

<style scoped>

.navbar{

    position:fixed;

    top:0;
    left:250px;
    right:0;

    height:75px;

   background: white;
   color: #222;

    display:flex;

    justify-content:space-between;

    align-items:center;

    padding:0 30px;

    box-shadow:0 2px 12px rgba(0,0,0,.08);

    z-index:999;

}

/* LEFT */

.navbar-left{

    display:flex;

    align-items:center;

    gap:20px;

}


/* SEARCH */

.search-box{

    width:380px;

    height:45px;

    background:#f5f7fa;

    border-radius:30px;

    display:flex;

    align-items:center;

    padding:0 18px;

    gap:12px;

}

.search-box i{

    color:gray;

}

.search-box input{

    width:100%;

    border:none;

    outline:none;

    background:transparent;

    font-size:15px;

}

/* RIGHT */

.navbar-right{

    display:flex;

    align-items:center;

    gap:20px;

}

/* ICON BUTTONS */

.icon-btn{

    width:42px;

    height:42px;

    border:none;

    background:#f5f7fa;

    border-radius:10px;

    cursor:pointer;

    position:relative;

    transition:.3s;

}

.icon-btn:hover{

    background:#eceff3;

}

.icon-btn i{

    font-size:20px;

}

.badge{

    position:absolute;

    top:-5px;

    right:-5px;

    width:18px;

    height:18px;

    border-radius:50%;

    background:#ef4444;

    color:white;

    font-size:11px;

    display:flex;

    justify-content:center;

    align-items:center;

}

/* PROFILE */

.profile{

    display:flex;

    align-items:center;

    gap:12px;

    padding-left:15px;

    border-left:1px solid #e5e7eb;

    cursor:pointer;

}

.profile img{

    width:45px;

    height:45px;

    border-radius:50%;

    object-fit:cover;

}

.profile-info{

    display:flex;

    flex-direction:column;

}

.profile-info h4{

    font-size:15px;

    color: #222;
}

.profile-info span{

    font-size:12px;

    color:#7a7a7a;

}

.profile i{

    color:#777;

    font-size:14px;

}

</style>