// Scan Button

document
.getElementById("scanBtn")
.addEventListener("click", async () => {

    const file =
    document.getElementById("imageInput")
    .files[0];

    if(!file){
        alert("Choose image first");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    document.getElementById("result")
    .innerHTML =
    `<div class="card">Scanning...</div>`;

    try{

        const response =
        await fetch(
            "http://127.0.0.1:8000/scan",
            {
                method:"POST",
                body:formData
            }
        );

        const result =
        await response.json();

        let riskClass = "low";

        if(result.risk_level === "HIGH")
            riskClass = "high";

        if(result.risk_level === "MEDIUM")
            riskClass = "medium";

        let warning = "";

        if(result.risk_score >= 70){

            warning =
            `
            <div class="alert">
            🚨 HIGH PRIVACY RISK DETECTED
            </div>
            `;
        }

        const privacyScore =
        100 - result.risk_score;

        document.getElementById("result")
        .innerHTML = `

        ${warning}

        <div class="card">

            <h3>
            Risk Score:
            ${result.risk_score}/100
            </h3>

            <h3>
            Privacy Score:
            ${privacyScore}/100
            </h3>

            <h3 class="${riskClass}">
            ${result.risk_level}
            </h3>

            <hr>

            <b>Detected Items</b>

            <ul>
            ${
                result.detected.map(
                    item => `<li>${item}</li>`
                ).join("")
            }
            </ul>

        </div>

        `;
    }

    catch(error){

        document.getElementById("result")
        .innerHTML =
        `
        <div class="alert">
        Backend Connection Failed
        </div>
        `;
    }

});



// Download Safe Copy Button

document
.getElementById("downloadBtn")
.addEventListener("click", async () => {

    const file =
    document.getElementById("imageInput")
    .files[0];

    if(!file){
        alert("Choose image first");
        return;
    }

    const formData =
    new FormData();

    formData.append(
        "file",
        file
    );

    const response =
    await fetch(
        "http://127.0.0.1:8000/blur",
        {
            method:"POST",
            body:formData
        }
    );

    const blob =
    await response.blob();

    const url =
    window.URL.createObjectURL(blob);

    const a =
    document.createElement("a");

    a.href = url;
    a.download = "safe_image.png";

    a.click();

});