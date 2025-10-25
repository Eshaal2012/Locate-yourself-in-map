from flask import Flask, render_template,request,jsonify
from geopy.geocoders import Nominatim

app=Flask(__name__)
headers={'Content-Type':'application/json'}
geolocater=Nominatim(user_agent='locate_re_app')

@app.route("/")

def home():
    location=request.json.get('location')
    if not location:
        return jsonify({"error":"Location is required"}),400
    location=geolocater.geocode(location)
    if location:
        return jsonify({
            "latitude":location.latitude,
            "longitude":location.longitude,
            "display_name":location.address
        })
    else:
        return jsonify({"error":"Location not found"}),404
if __name__=="__main__":
    app.run(debug=True)