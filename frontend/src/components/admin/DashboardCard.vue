<script setup>

defineProps({

    title: {
        type: String,
        required: true
    },

    value: {
        type: [String, Number],
        required: true
    },

    icon: {
        type: String,
        required: true
    },

    color: {
        type: String,
        default: "#4CAF50"
    }

})

</script>

<template>

    <div class="dashboard-card">

        <div
            class="card-icon"
            :style="{ background: color }"
        >
            {{ icon }}
        </div>

        <div class="card-content">

            <p class="title">
                {{ title }}
            </p>

            <h2>
                {{ value }}
            </h2>

        </div>

    </div>

</template>

<style scoped>

.dashboard-card{

    background:#ffffff;

    border-radius:18px;

    padding:22px;

    display:flex;

    align-items:center;

    gap:18px;

    box-shadow:0 8px 20px rgba(0,0,0,.08);

    transition:.3s;

    cursor:pointer;

}

.dashboard-card:hover{

    transform:translateY(-6px);

    box-shadow:0 12px 25px rgba(0,0,0,.12);

}

.card-icon{

    width:65px;

    height:65px;

    border-radius:16px;

    display:flex;

    align-items:center;

    justify-content:center;

    font-size:30px;

    color:white;

}

.card-content{

    flex:1;

}

.title{

    color:#6c757d;

    margin-bottom:5px;

    font-size:15px;

}

h2{

    margin:0;

    font-size:30px;

    font-weight:700;

}

</style>