const form = document.getElementById("predictForm");
const result = document.getElementById("result");

const ctx = document.getElementById("predictionChart").getContext("2d");

let chart = new Chart(ctx, {
    type: "line",
    data: {
        labels: [],
        datasets: [{
            label: "Predicted Sales",
            data: [],
            borderWidth: 2
        }]
    }
});

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const payload = {
        TV: parseFloat(document.getElementById("tv").value),
        radio: parseFloat(document.getElementById("radio").value),
        newspaper: parseFloat(document.getElementById("news").value)
    };

    const res = await fetch("/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(payload)
    });

    const data = await res.json();
    result.innerText = `Prediction: ${data.predicted_sales.toFixed(2)}`;

    // Add to chart
    chart.data.labels.push(`Run ${chart.data.labels.length + 1}`);
    chart.data.datasets[0].data.push(data.predicted_sales);
    chart.update();
});
