async function getWeather() {
    const city = document.getElementById("cityname").value;
    if (city==""){
        alert("enter city name");
        return;
    }
    const fields = [];

    document.querySelectorAll('input[name="fields"]:checked').forEach(box => {
        fields.push(box.value);
    });
    if(fields.length==0){
        alert("select some fields");
        return;
    }

    const response = await fetch("http://127.0.0.1:8000/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            city: city,
            fields: fields
        })
    });

    const data = await response.json();

    console.log(data);

    let html = "";

    for (let key in data) {
        html += `<p><strong>${key}</strong> : ${data[key]}</p>`;
    }

    document.getElementById("info").innerHTML = html;
}