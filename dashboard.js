let stressChart = null;
document.addEventListener("DOMContentLoaded", function () {

    const analyzeBtn = document.getElementById("analyzeBtn");

    analyzeBtn.addEventListener("click", function () {

        const message = document.getElementById("message").value;

        fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        })
        .then(response => response.json())
        .then(data => {

            console.log(data);

            // Remove this later after testing
            // alert(data.stress_level);

            document.getElementById("stressLevel").innerHTML = data.stress_level;
            document.getElementById("stressScore").innerHTML = data.stress_score + " %";
            document.getElementById("confidence").innerHTML = data.confidence + " %";
            // Confidence Progress Bar


            document.getElementById("mood").innerHTML = data.mood;
            document.getElementById("riskLevel").innerHTML = data.risk_level;
            document.getElementById("summary").innerHTML = data.summary;
            console.log("Stress Level:", data.stress_level);
            // AI Recommendation

console.log(document.getElementById("recommendationText"));
const recommendation = document.getElementById("recommendationText");

if (data.stress_level.toLowerCase() === "high") {

    recommendation.innerHTML = `
    🔴 <b>High Stress Detected</b><br><br>
    • Take a short break.<br>
    • Reduce your workload if possible.<br>
    • Talk with your manager.<br>
    • Practice deep breathing for 5 minutes.<br>
    • Avoid overtime today.
    `;

}
else if (data.stress_level.toLowerCase() === "medium") {

    recommendation.innerHTML = `
    🟡 <b>Medium Stress Detected</b><br><br>
    • Take regular breaks.<br>
    • Stay hydrated.<br>
    • Prioritize important tasks.<br>
    • Maintain a healthy work-life balance.
    `;

}
else {

    recommendation.innerHTML = `
    🟢 <b>Low Stress Detected</b><br><br>
    • Great job!<br>
    • Keep maintaining your positive routine.<br>
    • Continue your healthy work habits.
    `;

}

            // Color based on prediction
            const level = document.getElementById("stressLevel");

            level.classList.remove("high", "medium", "low");

            if (data.stress_level.toLowerCase() === "high") {
                level.classList.add("high");
            }
            else if (data.stress_level.toLowerCase() === "medium") {
                level.classList.add("medium");
            }
            else {
                level.classList.add("low");
            }
            // Stress Visualization Chart
const score = data.stress_score;

if (stressChart) {
    stressChart.destroy();
}

const ctx = document.getElementById("stressChart").getContext("2d");

stressChart = new Chart(ctx, {
    type: "doughnut",
    data: {
        labels: ["Stress", "Remaining"],
        datasets: [{
            data: [score, 100 - score],
            backgroundColor: ["#ef4444", "#22c55e"]
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: "bottom"
            }
        }
    }
});

        })
    
        .catch(error => {
            console.log(error);
        });

    });

});