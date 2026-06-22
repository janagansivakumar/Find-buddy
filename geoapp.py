from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def iprequest():
    result = None
    if request.method == "POST":
        ip_address = request.form["ip_address"]
        url = f"http://ip-api.com/json/{ip_address}"
        response = requests.get(url)
        data = response.json()

        if data.get("status") == "success":
            maps_url = f"https://www.google.com/maps?q={data['lat']},{data['lon']}"
            result = {
                "ip": ip_address,
                "country": data["country"],
                "region": data["regionName"],
                "city": data["city"],
                "isp": data["isp"],
                "lat": data["lat"],
                "lon": data["lon"],
                "maps_url": maps_url
            }
        else:
            result = {"error": data.get("message", "Invalid IP")}
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
