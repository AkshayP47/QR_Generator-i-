const textEl = document.getElementById("text");
const generateBtn = document.getElementById("generate");
const qrImg = document.getElementById("qrimg");
const downloadLink = document.getElementById("download");
const API_URL = "https://qr-gen-api.onrender.com/api/qr";
// ...existing code...
async function generate() {
    const text = textEl.value.trim();
    if (!text) {
        alert("Enter some text or URL");
        return;
    }

    const payload = {
        text,
        size: parseInt(document.getElementById("size").value, 10) || 512,
        fill_color: document.getElementById("fill_color").value,
        back_color: document.getElementById("back_color").value,
    };

    generateBtn.disabled = true;
    generateBtn.textContent = "Generating...";

    try {
        const res = await fetch("http://127.0.0.1:5000/api/qr", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
        });
        const data = await res.json();
        if (data.error) {
            throw new Error(data.error);
        }
        qrImg.src = data.data_url;
        downloadLink.href = data.data_url;
    } catch (err) {
        alert("Error: " + err.message);
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate";
    }
}

generateBtn.addEventListener("click", generate);

// quick sample
textEl.value = "https://example.com";
