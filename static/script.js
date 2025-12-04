document.getElementById("predictForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    let size = document.getElementById("size").value;
    let bedrooms = document.getElementById("bedrooms").value;
    let bathrooms = document.getElementById("bathrooms").value;
    let location = document.getElementById("location").value;

    // Call FastAPI backendd
    let response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            size: parseFloat(size),
            bedrooms: parseInt(bedrooms),
            bathrooms: parseInt(bathrooms),
            location: parseInt(location)
        })
    });

    let data = await response.json();

    document.getElementById("result").innerText = "₹ " + data.price;
    document.getElementById("resultBox").classList.remove("hidden");
});
