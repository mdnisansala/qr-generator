function generateQR() {

    let text = document.getElementById("text").value;

    fetch("/qr", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    })
    .then(res => res.json())
    .then(data => {

        document.getElementById("result").innerHTML =
            "QR Created: <a href='/download/" + data.file + "' target='_blank'>Download QR</a>";

    });

}