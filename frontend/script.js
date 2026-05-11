const form = document.getElementById("uploadForm");
const resultDiv = document.getElementById("result");
const loadingDiv = document.getElementById("loading");

// Check if token exists
if (!form) {
    console.log("Form not found - user might not be logged in");
} else {
    form.addEventListener("submit", async (e) => {
        e.preventDefault();

        const fileInput = document.getElementById("mriFile");
        const file = fileInput.files[0];

        if (!file) return;

        loadingDiv.classList.remove("hidden");
        resultDiv.classList.add("hidden");

        const formData = new FormData();
        formData.append("file", file);

        const token = localStorage.getItem("token");

        try {
            const response = await fetch("/predict", {
                method: "POST",
                headers: {
                    "Authorization": `Bearer ${token}`
                },
                body: formData
            });

            if (!response.ok) {
                if (response.status === 401) {
                    window.location.href = "/login";
                    return;
                }
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();

            document.getElementById("disease").innerText = data.disease;
            document.getElementById("confidence").innerText = (data.confidence * 100).toFixed(2);
            document.getElementById("report").innerText = data.report;

            document.getElementById("heatmap").src =
                "/" + data.heatmap_path + "?t=" + new Date().getTime();

            loadingDiv.classList.add("hidden");
            resultDiv.classList.remove("hidden");
        } catch (error) {
            console.error("Error:", error);
            alert("Error analyzing MRI: " + error.message);
            loadingDiv.classList.add("hidden");
        }
    });
}
