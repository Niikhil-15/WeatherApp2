from flask import Flask, render_template, request, jsonify
from weather import main as getWeatherData
from weather import get_data as latLonData
from weather import reverse_geocode as reverseGeocode

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])

def index():
    data = None
    city = 'Ranchi'
    if request.method == 'POST':
        city = request.form['cityName']
        state = request.form['stateName']
        country = request.form['countryName']
       
        data = getWeatherData(city, state, country)
    return render_template("index.html",city = city, data = data)

@app.route('/get-coords', methods=['GET','POST'])
def get_coords():
    data = request.get_json(force=True)  # force=True ensures parsing even if headers are missing
    lat = data.get('lat')
    lon = data.get('lon')
    loc = reverseGeocode(lat, lon) or f"({lat},{lon})"
    weather_data = latLonData(lat,lon)


    # Ensure the dataclass is converted into a JSON-serializable dict
    return jsonify({
            "lat": lat,
            "lon": lon,
            "city" : loc,
            "data": {
                "main": weather_data.main,
                "description": weather_data.description,
                "icon": weather_data.icon,
                "temp": weather_data.temp
            }
     })

    # print(f"📍 Latitude: {lat}, Longitude: {lon}")  # This will print in terminal

    # return jsonify({"status": "ok", "lat": lat, "lon": lon})

if __name__ == "__main__":
    app.run(debug=True)