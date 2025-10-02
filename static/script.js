const form = document.getElementById("predictForm");
const resultEl = document.getElementById("result");

form.addEventListener("submit", async (e) => {
    e.preventDefault();  // Page reload nahi hoga

    // Form data collect karna
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    try {
        // Backend API call
        const response = await fetch("/predict", {
            method: "POST",
            body: new URLSearchParams(data)
        });

        const result = await response.json();

        if(result.result){
            resultEl.innerText = result.result;
        } else {
            resultEl.innerText = "Error: " + result.error;
        }
    } catch (err) {
        resultEl.innerText = "Error: " + err.message;
    }
});
