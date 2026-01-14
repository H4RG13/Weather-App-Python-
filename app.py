from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    city = ""
    
    if request.method == "POST":
        city = request.form["city"]
        
        # For now, let's hardcode Cebu coordinates if user types "Cebu"
        if city.lower() == "cebu":
            lat, lon = 10.3157, 123.8854
        else:
            # Default to Manila if unknown
            lat, lon = 14.5995, 120.9842

        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        response = requests.get(url).json()

        if "current_weather" in response:
            weather = response["current_weather"]

    return render_template("index.html", weather=weather, city=city)

if __name__ == "__main__":
    app.run(debug=True)
