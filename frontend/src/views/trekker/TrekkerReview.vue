<script setup>

import { ref } from "vue"
import { useRoute, useRouter } from "vue-router"
import { apiRequest } from "@/services/api"

import Navbar from "@/components/NavBar.vue"
import Sidebar from "@/components/SideBar.vue"


const route = useRoute()
const router = useRouter()


// Trek ID MyBookings se aa rahi hai
const trekId = ref(route.query.trek_id || null)

const rating = ref(5)
const comment = ref("")

const loading = ref(false)
const error = ref("")
const success = ref("")


// ================= SUBMIT REVIEW =================

const submitReview = async () => {

    if (!trekId.value) {

        error.value = "Trek information not found."

        return
    }


    if (
        !rating.value ||
        rating.value < 1 ||
        rating.value > 10
    ) {

        error.value =
            "Rating must be between 1 and 10."

        return
    }


    try {

        loading.value = true

        error.value = ""
        success.value = ""


        const response = await apiRequest(

            "/api/trekker/review",

            "POST",

            {
                trek_id: Number(trekId.value),
                rating: Number(rating.value),
                comment: comment.value
            },

            true

        )


        console.log(
            "Review Response:",
            response
        )


        success.value =
            response.message ||
            "Review added successfully"


        // Back to My Bookings

        setTimeout(() => {

            router.push("/trekker/bookings")

        }, 1000)


    } catch (err) {

        console.error(
            "Review Error:",
            err
        )

        error.value =
            err.message ||
            "Failed to add review"


    } finally {

        loading.value = false

    }

}

</script>

<template>

    <div class="trekker-page">

        <Navbar />

        <div class="body">

            <Sidebar />


            <main class="trekker-content">

                <div class="page-header">

                    <div>

                        <h1>
                            Add Review
                        </h1>

                        <p>
                            Share your experience with TrekMate
                        </p>

                    </div>

                </div>


                <!-- REVIEW CARD -->

                <div class="review-card">

                    <div class="review-icon">
                        ⭐
                    </div>


                    <h2>
                        How was your trek?
                    </h2>


                    <p class="review-subtitle">
                        Your feedback helps other trekkers.
                    </p>


                    <!-- RATING -->

                    <div class="form-group">

                        <label>
                            Rating
                        </label>

                        <select v-model="rating">

                            <option :value="1">
                                1 - Very Poor
                            </option>

                            <option :value="2">
                                2
                            </option>

                            <option :value="3">
                                3
                            </option>

                            <option :value="4">
                                4
                            </option>

                            <option :value="5">
                                5 - Average
                            </option>

                            <option :value="6">
                                6
                            </option>

                            <option :value="7">
                                7
                            </option>

                            <option :value="8">
                                8
                            </option>

                            <option :value="9">
                                9
                            </option>

                            <option :value="10">
                                10 - Excellent
                            </option>

                        </select>

                    </div>


                    <!-- COMMENT -->

                    <div class="form-group">

                        <label>
                            Your Review
                        </label>

                        <textarea
                            v-model="comment"
                            rows="5"
                            placeholder="Tell us about your trek experience..."
                        ></textarea>

                    </div>


                    <!-- ERROR -->

                    <div
                        v-if="error"
                        class="error-message"
                    >

                        {{ error }}

                    </div>


                    <!-- SUCCESS -->

                    <div
                        v-if="success"
                        class="success-message"
                    >

                        {{ success }}

                    </div>


                    <!-- BUTTON -->

                    <button
                        class="submit-btn"
                        :disabled="loading"
                        @click="submitReview"
                    >

                        {{
                            loading
                                ? "Submitting..."
                                : "⭐ Submit Review"
                        }}

                    </button>


                </div>

            </main>

        </div>

    </div>

</template>

<style scoped>

.trekker-page {
    min-height: 100vh;
    background: #f5f7fb;
}

.body {
    display: flex;
    min-height: 100vh;
}

.trekker-content {
    flex: 1;
    margin-left: 250px;
    padding: 100px 35px 35px;
}


.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    margin: 0;
    font-size: 30px;
    font-weight: 700;
    color: #1f2937;
}

.page-header p {
    margin-top: 7px;
    color: #6b7280;
    font-size: 15px;
}


.review-card {
    max-width: 700px;
    margin: 0 auto;

    padding: 35px;

    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 16px;

    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.06);
}


.review-icon {
    width: 65px;
    height: 65px;

    margin: 0 auto 18px;

    display: flex;
    align-items: center;
    justify-content: center;

    background: #fff7d6;
    border-radius: 50%;

    font-size: 30px;
}


.review-card h2 {
    margin: 0;

    text-align: center;

    font-size: 24px;
    font-weight: 700;

    color: #1f2937;
}

.review-subtitle {
    margin: 8px 0 30px;

    text-align: center;

    color: #6b7280;
    font-size: 14px;
}


.form-group {
    margin-bottom: 22px;
}

.form-group label {
    display: block;

    margin-bottom: 8px;

    font-size: 14px;
    font-weight: 600;

    color: #374151;
}



.form-group select {
    width: 100%;

    padding: 12px 14px;

    border: 1px solid #d1d5db;
    border-radius: 8px;

    background: white;

    font-size: 14px;

    outline: none;

    cursor: pointer;
}

.form-group select:focus {
    border-color: #2563eb;
}



.form-group textarea {
    width: 100%;

    padding: 12px 14px;

    border: 1px solid #d1d5db;
    border-radius: 8px;

    font-size: 14px;

    resize: vertical;

    outline: none;

    box-sizing: border-box;

    font-family: inherit;
}

.form-group textarea:focus {
    border-color: #2563eb;
}


.submit-btn {
    width: 100%;

    padding: 13px;

    border: none;
    border-radius: 8px;

    background: #2563eb;
    color: white;

    font-size: 15px;
    font-weight: 600;

    cursor: pointer;

    transition: 0.2s ease;
}

.submit-btn:hover {
    background: #1d4ed8;
}

.submit-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}



.error-message {
    margin-bottom: 18px;

    padding: 12px 15px;

    border-radius: 8px;

    background: #fee2e2;
    color: #b91c1c;

    font-size: 14px;
}


.success-message {
    margin-bottom: 18px;

    padding: 12px 15px;

    border-radius: 8px;

    background: #dcfce7;
    color: #15803d;

    font-size: 14px;
}

.dark .trekker-page {
    background: #111827;
}

.dark .page-header h1 {
    color: #f9fafb;
}

.dark .page-header p {
    color: #9ca3af;
}

.dark .review-card {
    background: #1f2937;
    border-color: #374151;
}

.dark .review-card h2 {
    color: #f9fafb;
}

.dark .review-subtitle {
    color: #9ca3af;
}

.dark .form-group label {
    color: #d1d5db;
}

.dark .form-group select,
.dark .form-group textarea {
    background: #111827;
    border-color: #4b5563;
    color: #f9fafb;
}


@media (max-width: 900px) {

    .trekker-content {
        margin-left: 0;
        padding: 95px 20px 30px;
    }

    .review-card {
        max-width: 100%;
    }

}

@media (max-width: 600px) {

    .review-card {
        padding: 25px 20px;
    }

    .page-header h1 {
        font-size: 25px;
    }

}
</style>