<script setup>

import { ref, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";

import Navbar from "@/components/NavBar.vue";
import Sidebar from "@/components/SideBar.vue";

import { apiRequest } from "@/services/api";


const route = useRoute();

const router = useRouter();


// ================= TREKS =================

const treks = ref([]);

const selectedTrekId = ref(
    route.params.trekId || ""
);


// ================= IMAGES =================

const images = ref([]);

const selectedFile = ref(null);


// ================= STATUS =================

const loading = ref(false);

const error = ref("");


// ================= FETCH TREKS =================

const fetchTreks = async () => {

    try {

        const data = await apiRequest(
            "/api/treks"
        );

        console.log("Treks:", data);

        treks.value = data.treks || [];

    } catch (err) {

        console.error(
            "Treks API Error:",
            err
        );

        error.value = err.message;

    }

};


// ================= FETCH IMAGES =================

const fetchImages = async () => {

    if (!selectedTrekId.value) {

        images.value = [];

        return;

    }

    loading.value = true;

    error.value = "";


    try {

        const data = await apiRequest(
            `/api/trek/${selectedTrekId.value}/images`
        );

        console.log(
            "Trek Images:",
            data
        );

        images.value = data.images || [];

    } catch (err) {

        console.error(
            "Images API Error:",
            err
        );

        error.value = err.message;

        images.value = [];

    } finally {

        loading.value = false;

    }

};


// ================= TREK CHANGE =================

const trekChanged = async () => {

    selectedFile.value = null;

    await fetchImages();

};


// ================= SELECT IMAGE =================

const handleFileChange = (event) => {

    selectedFile.value =
        event.target.files[0] || null;

};


// ================= UPLOAD IMAGE =================

const uploadImage = async () => {

    if (!selectedTrekId.value) {

        error.value =
            "Please select a trek first.";

        return;

    }


    if (!selectedFile.value) {

        error.value =
            "Please select an image first.";

        return;

    }


    loading.value = true;

    error.value = "";


    try {

        const formData = new FormData();

        formData.append(
            "image",
            selectedFile.value
        );


        const data = await apiRequest(

            `/api/admin/trek/${selectedTrekId.value}/images`,

            "POST",

            formData

        );


        console.log(
            "Upload Response:",
            data
        );


        selectedFile.value = null;


        await fetchImages();


    } catch (err) {

        console.error(
            "Upload Error:",
            err
        );

        error.value =
            err.message;

    } finally {

        loading.value = false;

    }

};


// ================= DELETE IMAGE =================

const deleteImage = async (imageId) => {

    const confirmDelete = confirm(
        "Are you sure you want to delete this image?"
    );


    if (!confirmDelete) {

        return;

    }


    loading.value = true;

    error.value = "";


    try {

        await apiRequest(

            `/api/admin/image/${imageId}`,

            "DELETE"

        );


        await fetchImages();


    } catch (err) {

        console.error(
            "Delete Image Error:",
            err
        );

        error.value =
            err.message;

    } finally {

        loading.value = false;

    }

};


// ================= PAGE LOAD =================

onMounted(async () => {

    await fetchTreks();


    if (selectedTrekId.value) {

        await fetchImages();

    }

});

</script>

<template>

    <div class="admin-layout">

        <!-- ================= NAVBAR ================= -->

        <Navbar />


        <!-- ================= SIDEBAR ================= -->

        <Sidebar />


        <!-- ================= MAIN CONTENT ================= -->

        <main class="content">


            <!-- ================= PAGE HEADER ================= -->

            <div class="page-header">

                <div>

                    <h1>
                        Trek Images
                    </h1>

                    <p>
                        Upload and manage images for TrekMate treks
                    </p>

                </div>


                <button
                    class="back-btn"
                    @click="router.back()"
                >
                    ← Back
                </button>

            </div>



            <!-- ================= SELECT TREK ================= -->

            <div class="trek-info-card">

                <h2>
                    Select Trek
                </h2>


                <p>
                    Select a trek to upload or manage its images.
                </p>


                <select
                    v-model="selectedTrekId"
                    @change="trekChanged"
                    class="trek-select"
                >

                    <option value="">
                        Select a trek
                    </option>


                    <option
                        v-for="trek in treks"
                        :key="trek.trek_id"
                        :value="trek.trek_id"
                    >

                        {{ trek.trek_name }}
                        -
                        {{ trek.location }}

                    </option>

                </select>

            </div>



            <!-- ================= UPLOAD SECTION ================= -->

            <div
                v-if="selectedTrekId"
                class="upload-section"
            >

                <div class="section-header">

                    <div>

                        <h2>
                            Upload Trek Image
                        </h2>

                        <p>
                            Add an image for the selected trek
                        </p>

                    </div>

                </div>


                <div class="upload-box">


                    <!-- FILE INPUT -->

                    <input
                        type="file"
                        accept="image/*"
                        @change="handleFileChange"
                    />


                    <!-- SELECTED FILE -->

                    <p
                        v-if="selectedFile"
                        class="selected-file"
                    >

                        Selected:
                        {{ selectedFile.name }}

                    </p>


                    <!-- UPLOAD BUTTON -->

                    <button
                        class="upload-btn"
                        @click="uploadImage"
                        :disabled="loading"
                    >

                        {{ loading
                            ? "Uploading..."
                            : "Upload Image"
                        }}

                    </button>

                </div>

            </div>



            <!-- ================= ERROR MESSAGE ================= -->

            <p
                v-if="error"
                class="error-message"
            >
                {{ error }}
            </p>



            <!-- ================= EXISTING IMAGES ================= -->

            <div
                v-if="selectedTrekId"
                class="images-section"
            >


                <!-- SECTION HEADER -->

                <div class="section-header">

                    <div>

                        <h2>
                            Trek Images
                        </h2>

                        <p>
                            Existing images for the selected trek
                        </p>

                    </div>

                </div>



                <!-- ================= LOADING ================= -->

                <div
                    v-if="loading"
                    class="loading"
                >

                    Loading images...

                </div>



                <!-- ================= NO IMAGES ================= -->

                <div
                    v-else-if="images.length === 0"
                    class="no-data"
                >

                    No images found for this trek.

                </div>



                <!-- ================= IMAGE GRID ================= -->

                <div
                    v-else
                    class="image-grid"
                >


                    <!-- IMAGE CARD -->

                    <div
                        v-for="image in images"
                        :key="image.image_id"
                        class="image-card"
                    >


                        <!-- IMAGE -->

                        <img
                            :src="`http://127.0.0.1:5000/${image.image_url}`"
                            alt="Trek Image"
                            class="trek-image"
                        />


                        <!-- DELETE BUTTON -->

                        <button
                            class="delete-btn"
                            @click="deleteImage(image.image_id)"
                        >

                            Delete

                        </button>


                    </div>

                </div>

            </div>



            <!-- ================= NOTHING SELECTED ================= -->

            <div
                v-else
                class="select-message"
            >

                <p>
                    Please select a trek to manage its images.
                </p>

            </div>


        </main>

    </div>

</template>



<style scoped>

.admin-layout {
    min-height: 100vh;
    background: #f5f7fb;
}



.content {
    margin-left: 250px;
    padding: 90px 35px 40px;
    min-height: 100vh;
}



.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.page-header h1 {
    margin: 0;
    font-size: 30px;
    font-weight: 700;
    color: #222;
}

.page-header p {
    margin-top: 6px;
    color: #777;
}


.back-btn {
    border: none;
    padding: 10px 18px;
    border-radius: 8px;
    background: #e9edf5;
    color: #333;
    font-size: 14px;
    cursor: pointer;
    transition: 0.2s;
}

.back-btn:hover {
    background: #dce2ed;
}


.trek-info-card {
    background: white;
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 25px;
    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.06);
}

.trek-info-card h2 {
    margin: 0 0 8px;
    font-size: 20px;
    color: #222;
}

.trek-info-card p {
    margin: 0;
    color: #777;
}



.upload-section {
    background: white;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 30px;
    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.06);
}

.upload-section h2 {
    margin-top: 0;
    margin-bottom: 20px;
    font-size: 20px;
    color: #222;
}


.upload-box {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 20px;
    border: 2px dashed #d7dce5;
    border-radius: 10px;
    background: #fafbfc;
}

.upload-box input[type="file"] {
    flex: 1;
    font-size: 14px;
}


.upload-btn {
    border: none;
    padding: 11px 20px;
    border-radius: 8px;
    background: #2563eb;
    color: white;
    font-size: 14px;
    cursor: pointer;
    transition: 0.2s;
}

.upload-btn:hover {
    background: #1d4ed8;
}


.images-section {
    background: white;
    padding: 25px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.06);
}

.section-header {
    margin-bottom: 20px;
}

.section-header h2 {
    margin: 0;
    font-size: 21px;
    color: #222;
}

.section-header p {
    margin-top: 6px;
    color: #777;
}


.image-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
}


.image-card {
    background: #fafbfc;
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    overflow: hidden;
    transition: 0.2s;
}

.image-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);
}


.image-card img {
    width: 100%;
    height: 180px;
    object-fit: cover;
    display: block;
}


.delete-btn {
    width: calc(100% - 20px);
    margin: 10px;
    padding: 9px;
    border: none;
    border-radius: 7px;
    background: #ef4444;
    color: white;
    cursor: pointer;
    font-size: 13px;
    transition: 0.2s;
}

.delete-btn:hover {
    background: #dc2626;
}


.no-data {
    padding: 45px;
    text-align: center;
    color: #888;
    background: #fafbfc;
    border-radius: 10px;
}


.loading {
    padding: 35px;
    text-align: center;
    color: #666;
}


.error-message {
    padding: 15px;
    border-radius: 8px;
    background: #fee2e2;
    color: #b91c1c;
}


@media (max-width: 1100px) {

    .image-grid {
        grid-template-columns: repeat(3, 1fr);
    }

}


@media (max-width: 800px) {

    .content {
        margin-left: 0;
        padding: 80px 20px 30px;
    }

    .image-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .upload-box {
        flex-direction: column;
        align-items: stretch;
    }

}


@media (max-width: 500px) {

    .page-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 15px;
    }

    .image-grid {
        grid-template-columns: 1fr;
    }

}

</style>