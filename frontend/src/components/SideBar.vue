<script setup>

import { computed } from "vue";
import { useRoute } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const route = useRoute();

const authStore = useAuthStore();

const menuItems = computed(() => {

    if (authStore.role === "admin") {

        return [

            { title: "Dashboard", icon: "📊", path: "/admin/dashboard" },

            { title: "Staff", icon: "👨‍💼", path: "/admin/staff" },

            { title: "Treks", icon: "🏔️", path: "/admin/treks" },

            { title: "Bookings", icon: "📅", path: "/admin/bookings" },

            { title: "Payments", icon: "💳", path: "/admin/payments" },

            { title: "Profile", icon: "👤", path: "/admin/profile" }

        ];

    }

    if (authStore.role === "staff") {

        return [

            { title: "Dashboard", icon: "📊", path: "/staff/dashboard" },

            { title: "My Treks", icon: "🥾", path: "/staff/my-treks" },

            { title: "Bookings", icon: "📅", path: "/staff/bookings" },

            { title: "Trekkers", icon: "👥", path: "/staff/trekkers" },

            { title: "Trek History", icon: " 🥾", path: "/staff/history" },

            { title: "Profile", icon: "👤", path: "/staff/profile" }

        ];

    }

    return [

        { title: "Dashboard", icon: "📊", path: "/trekker/dashboard" },

        { title: "Treks", icon: "🏔️", path: "/trekker/treks" },

        { title: " My Bookings", icon: "📅", path: "/trekker/bookings" },

        { title: "Payments", icon: "💳", path: "/trekker/payment-history" },

        { title: "Profile", icon: "👤", path: "/trekker/profile" },

        { title: "Trek History", icon: "🏔️", path: "/trekker/history" }


    ];

});

</script>

<template>

    <aside class="sidebar">

        <div class="logo-section">

            <div class="logo-box">

                🏔️

            </div>

            <div>

                <h2>TrekMate</h2>

                <p>Adventure Awaits</p>

            </div>

        </div>

        <nav>

            <RouterLink

                v-for="item in menuItems"

                :key="item.path"

                :to="item.path"

                class="menu-item"

                :class="{

                    active: route.path === item.path

                }"

            >

                <span class="icon">

                    {{ item.icon }}

                </span>

                <span>

                    {{ item.title }}

                </span>

            </RouterLink>

        </nav>

    </aside>

</template> 

<style scoped>

.sidebar{

    width:250px;

    height:100vh;

    position:fixed;

    left:0;

    top:0;

    background:#055225;

    color:white;

    display:flex;

    flex-direction:column;

    box-shadow:5px 0 20px rgba(0,0,0,.15);

}

.logo-section{

    display:flex;

    align-items:center;

    gap:13px;

    padding:20px;

    border-bottom:1px solid rgba(255,255,255,.12);

}

.logo-box{

    width:60px;

    height:60px;

    border-radius:15px;

    background:white;

    display:flex;

    justify-content:center;

    align-items:center;

    font-size:25px;

}

.logo-section h2{

    margin:0;

    font-size:30px;

    font-weight:500;

}

.logo-section p{

    margin-top:5px;

    font-size:15px;

    color:#d1fae5;

}

nav{

    margin-top:20px;

    display:flex;

    flex-direction:column;

}

.menu-item{

    display:flex;

    align-items:center;

    gap:15px;

    padding:15px 25px;

    color:white;

    text-decoration:none;

    font-size:18px;

    transition:.3s;

}

.menu-item:hover{

    background:rgba(255,255,255,.08);

}

.active{

    background:white;

    color:#063f1e;

    border-radius:14px;

    margin:0 15px;

    font-weight:600;

}

.icon{

    font-size:22px;

    width:30px;

    text-align:center;

}

</style>