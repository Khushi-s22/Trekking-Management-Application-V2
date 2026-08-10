const BASE_URL = "http://127.0.0.1:5000";

export async function apiRequest(
    endpoint,
    method = "GET",
    body = null,
    auth = true
) {
    const headers = {};

    if (!(body instanceof FormData)) {
        headers["Content-Type"] = "application/json";
    }

    if (auth) {
        const token = localStorage.getItem("token");

        if (token) {
            headers["Authorization"] = `Bearer ${token}`;
        }
    }

    const options = {
        method,
        headers
    };

    if (body) {
        options.body =
            body instanceof FormData
                ? body
                : JSON.stringify(body);
    }

    console.log("Headers:", headers);

    const response = await fetch(
        `${BASE_URL}${endpoint}`,
        options
    );

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.message || "Something went wrong");
    }

    return data;
}

export default BASE_URL;