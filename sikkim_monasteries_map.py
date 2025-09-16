from flask import Flask, jsonify
from flask_cors import CORS
import geopandas as gpd

app = Flask(__name__)
CORS(app)

# Load Sikkim GeoJSON (optional)
try:
    sikkim = gpd.read_file("sikkim.geojson")
    center = [sikkim.geometry.centroid.y.mean(), sikkim.geometry.centroid.x.mean()]
    sikkim_geojson = sikkim.__geo_interface__
except Exception as e:
    print("⚠️ Could not load sikkim.geojson:", e)
    center = [27.5, 88.5]
    sikkim_geojson = None

# Monastery data (from your research)
monasteries = {
    "Old Rumtek Monastery": [27.2900, 88.3960, "Original site of Rumtek Monastery"],
    "Rumtek Dharma Chakra Centre": [27.3244, 88.5942, "Seat of the Karmapa, most famous in Sikkim"],
    "Kathog Dorjeden Monastery": [27.2500, 88.5500, "Estimated location in South Sikkim"],
    "Linkoed Monastery": [27.330805, 88.579484, "Alternative name for Lingdum Monastery"],
    "Rinak Monastery": [27.170000, 88.640000, "Located in Rinak town"],
    "Simig Monastery": [27.2830, 88.6200, "Spelling variation of Simik Monastery"],
    "Pathing Matsang Monastery": [27.3800, 88.6000, "Estimated location in North Sikkim"],
    "Ray Mindu Katenling Monastery": [27.319950, 88.560303, "Also known as Rey Monastery"],
    "Pabyuk Monastery": [27.299428, 88.628058, "Also known as Tashi Choling Gonpa"],
    "Tsangek Monastery": [27.2800, 88.5800, "Estimated location in East Sikkim"],
    "Tsulakhang Monastery": [27.330000, 88.610000, "Palace and temple complex in Gangtok"],
    "Sang Monastery": [27.2400, 88.5400, "Also known as Sumin Gonpa Monastic School"],
    "Samdong Mintokgang Monastery": [27.3672, 88.5947, "Located near Samdur, Gangtok"],
    "Martam Namdzong": [27.2700, 88.5400, "Also known as Karma Tashi Lhundup Chokhorling Gonpa"],
    "Thumon Monastery": [27.5000, 88.5800, "Estimated location in North Sikkim"],
    "Sumon Thubten Gatsalling Monastery": [27.2400, 88.5400, "Also known as Sumin Gonpa"],
    "Amba Mamring Monastery": [27.1700, 88.6700, "Located near Mamring"],
    "Choten Monastery": [27.3300, 88.6100, "Chorten means stupa, likely a small site"],
    "Martam Tsangkhar Monastery": [27.2700, 88.5400, "Also known as Tsangkhar Tashi Choling Gonpa"],
    "Pandam Tashi Palden Monastery": [27.2200, 88.5000, "Estimated location in West or South Sikkim"],
    "Raloong Monastery": [27.3001, 88.2850, "Spelling variation of Ralong Monastery"],
    "Radong Tensung Monastery": [27.3000, 88.2800, "Estimated location near Ralong"],
    "Sang-Ngor Ngor Gonpa Monastery": [27.3000, 88.6400, "Located in Rongek, P.O. Raj Bhawan"],
    "Bakcham Monastery": [27.6900, 88.6400, "Located in Bakcham village, North Sikkim"],
    "Kagon Tshechhogling Monastery": [27.3200, 88.6000, "Also known as Chandmari Kagyud Gonpa"],
    "Tingkye Gonjang Monastery": [27.3500, 88.6000, "Estimated location near Gangtok"],
    "Khatek Pema Choling Monastery": [27.3000, 88.2500, "Estimated location in West Sikkim"],
    "Dichen Choling Monastery": [27.339003, 88.608306, "Also known as Tamang Dechen Choling Gonpa"],
    "Taglung Domsumling Monastery": [30.133333, 91.100000, "Located in Tibet, not Sikkim"],
    "Dolepchen Boudha Sanskrit Monastery": [27.2000, 88.6300, "Also known as Dolepchan Gurung Gonpa"],
    "Singtam Karma Thuje Choling Monastery": [27.2346, 88.5004, "Located in Singtam town"],
    "Lingdum Zurmang Monastery": [27.3169, 88.6719, "Spelling variation of Lingdum Monastery"],
    "Burtuk Ugen Pemacholing Monastery": [27.3800, 88.6000, "Located in Burtuk, Gangtok"],
    "Duchi Gyalton Monastery": [27.3200, 88.5800, "Estimated location in East Sikkim"],
    "Bongyong Ani Gonpa": [27.3200, 88.6000, "Ani Gonpa means nunnery, estimated location"],
}

@app.route("/api/monasteries", methods=["GET"])
def get_monasteries():
    data = []
    for name, details in monasteries.items():
        coords = details[:2]
        info = details[2]
        # filter out invalid (e.g., outside Sikkim like Tibet)
        if 20 < coords[0] < 30 and 88 < coords[1] < 89:
            data.append({
                "name": name,
                "coords": coords,
                "description": info
            })
    return jsonify(data)

@app.route("/api/center", methods=["GET"])
def get_center():
    return jsonify({"center": center})

@app.route("/api/geojson", methods=["GET"])
def get_geojson():
    if sikkim_geojson:
        return jsonify(sikkim_geojson)
    return jsonify({"error": "GeoJSON not available"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5000)
