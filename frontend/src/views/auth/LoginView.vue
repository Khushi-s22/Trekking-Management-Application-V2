<script setup>

import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const authStore = useAuthStore();

const email = ref("");
const password = ref("");

const emailError = ref("");
const passwordError = ref("");

function validateForm() {

    emailError.value = "";
    passwordError.value = "";

    let valid = true;

    // Email Required
    if (!email.value.trim()) {
        emailError.value = "Email is required";
        valid = false;
    }

    // Email Format
    else {

        const emailRegex =
            /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (!emailRegex.test(email.value)) {

            emailError.value =
                "Enter a valid email";

            valid = false;

        }

    }

    // Password Required
    if (!password.value.trim()) {

        passwordError.value =
            "Password is required";

        valid = false;

    }

    return valid;

}

async function handleLogin() {

    console.log("Button Clicked");

    if (!validateForm()) {
        return;
    }

    const success = await authStore.login(
        email.value,
        password.value
    );

    if (!success) {
        return;
    }

    if (authStore.role === "admin") {

        router.push("/admin/dashboard");

    }

    else if (authStore.role === "staff") {

        router.push("/staff/dashboard");

    }

    else if (authStore.role === "trekker") {

        router.push("/trekker/dashboard");

    }

}

</script>

<template>
      <div class="login-page">

    <div class="overlay">

      <div class="login-card">

        <h1 class="logo">🏔️ TrekMate</h1>

        <p class="tagline">
          Your Adventure Starts Here
        </p>

        <h2>Welcome Back!</h2>

        <form @submit.prevent="handleLogin">

          <div class="mb-3">
            <label for="email">Email</label>

            <input
              id="email"
              name="email"
              type="email"
              class="form-control"
              placeholder="Enter your email"
              v-model ="email"
            >
          </div>
          <p class="error"  v-if="emailError">{{ emailError }}</p>

          <div class="mb-4">
            <label for="password">Password</label>

            <input
              id="password"
              name="password"
              type="password"
              class="form-control"
              placeholder="Enter your password"
              v-model ="password"
            >
          </div>
          <p class="error" v-if="passwordError">{{ passwordError }}</p>

          <p class="error" v-if="authStore.error">
                {{ authStore.error }}
          </p>

          <button
                class="btn btn-success w-100"
                type="submit"
                :disabled="authStore.loading"
>

                <span v-if="authStore.loading">
                    Logging In...
                </span>

                <span v-else>
                    Login
                </span>

            </button>

        </form>

        <p class="register-text">

          Don't have an account?

          <router-link to="/register">
            Register
          </router-link>

        </p>

      </div>

    </div>

  </div>

</template>


<style scoped>

.login-page{

    background:url("../../assets/images/home-bg.png");
    background-size:cover;
    background-position:center;
    height:100vh;

}

.overlay{

    height:100%;
    background:rgba(0,0,0,.45);
    display:flex;
    justify-content:center;
    align-items:center;

}

.login-card{

    width:430px;
    background:rgb(250, 246, 246);
    padding:40px;
    border-radius:18px;
    box-shadow:0 10px 30px rgba(0,0,0,.3);

}

.logo{

    text-align:center;
    font-weight:bold;

}

.tagline{

    text-align:center;
    color:gray;
    margin-bottom:25px;

}

h2{

    text-align:center;
    margin-bottom:25px;

}

label{

    font-weight:600;
    margin-bottom:6px;

}

.form-control{

    height:48px;

}

.btn{

    height:48px;
    font-size:18px;

}

.register-text{

    text-align:center;
    margin-top:20px;

}

.register-text a{

    text-decoration:none;
    color:#198754;
    font-weight:bold;

}

.register-text a:hover{

    text-decoration:underline;

}

</style>