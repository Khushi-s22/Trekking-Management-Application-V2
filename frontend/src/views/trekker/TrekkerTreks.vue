<script setup>

import { ref , onMounted } from "vue"

import { useRouter } from "vue-router"

import { useTrekkerStore } from "@/stores/trekker"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"


const router = useRouter()
const trekImages = ref({})
const trekkerStore = useTrekkerStore()


// ================= FETCH TREKS =================

onMounted(async () => {

    try {

        await trekkerStore.fetchTreks()

        for (
            const trek
            of trekkerStore.treks
        ) {

            const images =
                await trekkerStore.fetchTrekImages(
                    trek.trek_id
                )

            trekImages.value[trek.trek_id] =
                images.length
                    ? `http://127.0.0.1:5000/${images[0].image_url}`
                    : null

        }

    } catch (error) {

        console.error(
            "Treks Page Error:",
            error
        )

    }

})

// ================= VIEW TREK =================

const viewTrek = (trekId) => {

    router.push(
        `/treks/${trekId}`
    )

}

const getTrekImage = async (trekId) => {

    const images =
        await trekkerStore.fetchTrekImages(trekId)

    if (images.length) {

        return `http://127.0.0.1:5000/${images[0].image_url}`

    }

    return null

}

</script>

<template>

    <div class="trekker-treks-page">

        <Navbar />

        <div class="body">

            <Sidebar />

            <main class="treks-content">

                <!-- HEADER -->

                <div class="page-header">

                    <div>

                        <h1>
                            Explore Treks
                        </h1>

                        <p>
                            Discover your next adventure with TrekMate
                        </p>

                    </div>

                </div>


                <!-- LOADING -->

                <div
                    v-if="trekkerStore.loading"
                    class="loading-message"
                >

                    Loading treks...

                </div>


                <!-- ERROR -->

                <div
                    v-else-if="trekkerStore.error"
                    class="error-message"
                >

                    {{ trekkerStore.error }}

                </div>


                <!-- TREKS -->

                <div
                    v-else-if="trekkerStore.treks.length"
                    class="treks-grid"
                >

                    <div
                        v-for="trek in trekkerStore.treks"
                        :key="trek.trek_id"
                        class="trek-card"
                    >

                        <!-- IMAGE -->

                        <div class="trek-image">

                            <img
                            v-if="trekImages[trek.trek_id]"
                            :src="trekImages[trek.trek_id]"
                            :alt="trek.trek_name"
                            />

                            <span v-else>
                                🏔️
                            </span>

                        </div>


                        <!-- CONTENT -->

                        <div class="trek-content">

                            <h2>
                                {{ trek.trek_name }}
                            </h2>

                            <p class="location">
                                📍 {{ trek.location }}
                            </p>

                            <p class="description">
                                {{ trek.description }}
                            </p>


                            <!-- INFO -->

                            <div class="trek-info">

                                <span>
                                    🥾 {{ trek.difficulty }}
                                </span>

                                <span>
                                    ⏱️ {{ trek.duration }}
                                </span>

                            </div>


                            <!-- PRICE -->

                            <div class="trek-bottom">

                                <div>

                                    <strong class="price">
                                        ₹{{ trek.price }}
                                    </strong>

                                    <span class="slots">
                                        {{ trek.available_slots }}
                                        slots
                                    </span>

                                </div>


                                <button
                                    class="view-btn"
                                    @click="
                                        viewTrek(
                                            trek.trek_id
                                        )
                                    "
                                >

                                    View Trek

                                </button>

                            </div>

                        </div>

                    </div>

                </div>


                <!-- EMPTY -->

                <div
                    v-else
                    class="empty-message"
                >

                    <div class="empty-icon">
                        🏔️
                    </div>

                    <h2>
                        No Treks Available
                    </h2>

                    <p>
                        There are no treks available right now.
                    </p>

                </div>

            </main>

        </div>

    </div>

</template>

<style scoped>

.trekker-treks-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
}

.treks-content {
    flex: 1;
    margin-left: 250px;
    padding: 35px;
    min-height: calc(100vh - 70px);
    box-sizing: border-box;
}


/* HEADER */

.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0 0 8px;
    font-size: 30px;
    color: #1f2937;
}

.page-header p {
    margin: 0;
    color: #6b7280;
}


/* GRID */

.treks-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
}


/* CARD */

.trek-card {
    background: white;
    border-radius: 18px;
    overflow: hidden;

    box-shadow:
        0 6px 20px rgba(0, 0, 0, 0.06);

    transition: 0.25s ease;
}

.trek-card:hover {
    transform: translateY(-5px);

    box-shadow:
        0 12px 28px rgba(0, 0, 0, 0.10);
}


/* IMAGE */

.trek-image {
    height: 180px;

    display: flex;
    align-items: center;
    justify-content: center;

    background:
        linear-gradient(
            135deg,
            #dbeafe,
            #e0e7ff
        );

    overflow: hidden;
}

.trek-image img {
    width: 100%;
    height: 100%;

    object-fit: cover;
    display: block;
}

.trek-image span {
    font-size: 65px;
}
/* CONTENT */

.trek-content {
    padding: 20px;
}

.trek-content h2 {
    margin: 0 0 8px;

    font-size: 20px;

    color: #1f2937;
}

.location {
    margin: 0 0 12px;

    color: #6b7280;

    font-size: 14px;
}

.description {
    min-height: 45px;

    margin-bottom: 18px;

    color: #6b7280;

    font-size: 14px;

    line-height: 1.5;
}


/* INFO */

.trek-info {
    display: flex;
    gap: 15px;

    margin-bottom: 20px;

    font-size: 13px;

    color: #4b5563;
}


/* BOTTOM */

.trek-bottom {
    display: flex;

    align-items: center;

    justify-content: space-between;

    padding-top: 15px;

    border-top: 1px solid #e5e7eb;
}

.price {
    display: block;

    font-size: 20px;

    color: #111827;
}

.slots {
    font-size: 12px;

    color: #6b7280;
}


/* BUTTON */

.view-btn {
    border: none;

    padding: 10px 16px;

    border-radius: 9px;

    background: #4f46e5;

    color: white;

    font-weight: 600;

    cursor: pointer;

    transition: 0.2s ease;
}

.view-btn:hover {
    background: #4338ca;
}


/* LOADING */

.loading-message {
    padding: 50px;

    background: white;

    border-radius: 15px;

    text-align: center;

    color: #6b7280;
}


/* ERROR */

.error-message {
    padding: 15px;

    border-radius: 10px;

    background: #fee2e2;

    color: #b91c1c;
}


/* EMPTY */

.empty-message {
    padding: 60px 30px;

    background: white;

    border-radius: 18px;

    text-align: center;
}

.empty-icon {
    font-size: 55px;
}

.empty-message h2 {
    color: #1f2937;
}

.empty-message p {
    color: #6b7280;
}


/* RESPONSIVE */

@media (max-width: 1100px) {

    .treks-grid {
        grid-template-columns: repeat(2, 1fr);
    }

}

@media (max-width: 800px) {

    .treks-content {
        margin-left: 0;
        padding: 20px;
    }

}

@media (max-width: 600px) {

    .treks-grid {
        grid-template-columns: 1fr;
    }

}

</style>