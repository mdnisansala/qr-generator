from flask import Flask, request, render_template, send_file
import qrcode
import io

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/qr")
def qr():

    qr_type = request.args.get("type")
    text = request.args.get("text")

    if not qr_type or not text:
        return "Missing data"

    # -------------------------
    # QR TYPE LOGIC
    # -------------------------

    if qr_type == "text":
        data = text

    elif qr_type == "url":
        data = text

    elif qr_type == "wifi":
        # format: ssid|password
        try:
            ssid, password = text.split("|")
            data = f"WIFI:T:WPA;S:{ssid};P:{password};;"
        except:
            return "WiFi format: ssid|password"

    elif qr_type == "contact":
        # format: name|phone
        try:
            name, phone = text.split("|")
            data = f"BEGIN:VCARD\nFN:{name}\nTEL:{phone}\nEND:VCARD"
        except:
            return "Contact format: name|phone"

    else:
        return "Invalid type"

    # generate QR
    img = qrcode.make(data)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    return send_file(buf, mimetype="image/png")


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)