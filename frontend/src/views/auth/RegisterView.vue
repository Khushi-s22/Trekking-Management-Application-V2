<script setup>

import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const authStore = useAuthStore();

const name = ref("");
const email = ref("");
const phone = ref("");
const password = ref("");

const nameError = ref("");
const emailError = ref("");
const phoneError = ref("");
const passwordError = ref("");

function validateForm() {

    nameError.value = "";
    emailError.value = "";
    phoneError.value = "";
    passwordError.value = "";

    let valid = true;

    // Name
    if (!name.value.trim()) {
        nameError.value = "Name is required";
        valid = false;
    }

    // Email
    if (!email.value.trim()) {

        emailError.value = "Email is required";
        valid = false;

    } else {

        const emailRegex =
            /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (!emailRegex.test(email.value)) {
            emailError.value = "Enter a valid email";
            valid = false;
        }

    }

    // Phone
    if (!phone.value.trim()) {

        phoneError.value = "Phone number is required";
        valid = false;

    } else if (!/^[0-9]{10}$/.test(phone.value)) {

        phoneError.value = "Phone number must be 10 digits";
        valid = false;

    }

    // Password
    if (!password.value.trim()) {

        passwordError.value = "Password is required";
        valid = false;

    } else if (password.value.length < 6) {

        passwordError.value = "Password must be at least 6 characters";
        valid = false;

    }

    return valid;
}

async function handleRegister() {

    console.log("Register button clicked");

     if (!validateForm()) return;

    const success = await authStore.register({

        trekker_name: name.value,
        email: email.value,
        phone_no: phone.value,
        password: password.value

    });

    if (success) {

        alert("Registration Successful");

        router.push("/login");

    }

}

</script>

<template>
  <div class="register-page">

    <div class="overlay">

      <div class="register-card">

        <h1 class="logo">🏔️ TrekMate</h1>

        <p class="tagline">
          Your Adventure Starts Here
        </p>

        <h2>Create Account</h2>

        <form  @submit.prevent="handleRegister">

          <div class="mb-3">
            <label  for="name">Full Name</label>
            <input
              id="name"
              name="name"
              type="text"
              class="form-control"
              placeholder="Enter your full name"
              v-model="name"
            >
          </div>

        <p class="error" v-if="nameError"> {{ nameError }} </p>

          <div class="mb-3">
            <label for="email">Email</label>
            <input
              id="email"
              name="email"
              type="email"
              class="form-control"
              placeholder="Enter your email"
              v-model="email"
            >
          </div>

          <p class="error" v-if="emailError">{{ emailError }}</p>

          <div class="mb-3">
            <label for="phone">Phone Number</label>
            <input
              id="phone"
              name="phone"
              type="text"
              class="form-control"
              placeholder="Enter your phone number"
              v-model="phone"
            >
          </div>

          <p class="error" v-if="phoneError">{{ phoneError }}</p>

          <div class="mb-3">
            <label>Password</label>
            <input
              id="password"
              name="password"
              type="password"
              class="form-control"
              placeholder="Enter password"
              v-model="password"
            >
          </div>

          <p class="error" v-if="passwordError">{{ passwordError }}</p>

          <p class="error" v-if="authStore.error">{{ authStore.error }}</p>

          <button
            type="submit"
            class="btn btn-success w-100"
            :disabled="authStore.loading"
          >
          <span v-if="authStore.loading"> Registering...</span>
           <span v-else>Register</span>
          </button>

         

        </form>

        <p class="login-text">

          Already have an account?

          <router-link to="/login">
            Login
          </router-link>

        </p>

      </div>

    </div>

  </div>
</template>



<style scoped>

.register-page{

    background:url("../../assets/images/home-bg.png");
    background-size:cover;
    background-position:center;
    background-repeat:no-repeat;
    min-height:100vh;
    overflow: hidden;

}

.overlay{

    width: 100%;
    height: 100%;
    background:rgba(0,0,0,.45);
    display:flex;
    justify-content:center;
    align-items:center;

}

.register-card{

    width:460px;
    background:rgba(255, 255, 255, 0.97);
    padding:25px;
    border-radius:20px;
    box-shadow:0 10px 30px rgba(0,0,0,.3);

}

.logo{

    text-align:center;
    font-weight:bold;

}

.tagline{

    text-align:center;
    color:#6c757d;
    margin-bottom:20px;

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
    font-weight:bold;

}

.login-text{

    text-align:center;
    margin-top:20px;

}

.login-text a{

    color:#198754;
    text-decoration:none;
    font-weight:bold;

}

.login-text a:hover{

    text-decoration:underline;

}

</style>