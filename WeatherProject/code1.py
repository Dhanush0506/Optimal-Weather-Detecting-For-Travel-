import numpy as np
import requests
from geopy.distance import geodesic
import csv

# CONFIGURATION
API_KEY = "411bd47138d5de2657e80c775bf6732e"  # <-- Replace this with your actual OpenWeatherMap API key
CENTER_LAT = 28.6139  # Example: New Delhi
CENTER_LON = 77.2090
RADIUS_KM = 30

# Step 1: Generate lat/lon points within the radius
def generate_points(center_lat, center_lon, radius_km):
    points = []
    for dlat in np.linspace(-0.3, 0.3, 20):  # ~30km grid
        for dlon in np.linspace(-0.3, 0.3, 20):
            lat = center_lat + dlat
            lon = center_lon + dlon
            if geodesic((center_lat, center_lon), (lat, lon)).km <= radius_km:
                points.append((round(lat, 4), round(lon, 4)))
    return points

# Step 2: Call OpenWeatherMap API
def get_temp(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data['main']['temp_max']
        else:
            print(f"❌ API call failed for ({lat}, {lon}), status code: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Exception for ({lat}, {lon}): {e}")
        return None

# Step 3: Collect temperatures
def collect_data():
    points = generate_points(CENTER_LAT, CENTER_LON, RADIUS_KM)
    temps = []
    valid_points = []

    for lat, lon in points:
        temp = get_temp(lat, lon)
        if temp is not None:
            temps.append(temp)
            valid_points.append((lat, lon, temp))

    return temps, valid_points

# Step 4: Filter and print results
ddef analyze():
    print("📡 Starting data collection...")
    temps, valid_points = collect_data()
    print(f"✅ Collected {len(valid_points)} valid points")

    if not temps:
        return print("❌ No temperature data collected. Check API key, rate limits, or internet connection.")

    avg_temp = sum(temps) / len(temps)
    print(f"\n🌡 Average High Temperature in Area: {round(avg_temp, 2)}°C")

    hot_points = [(lat, lon, temp) for lat, lon, temp in valid_points if temp > avg_temp]

    print("\n📍 Locations with Above-Average High Temp:")
    for lat, lon, temp in hot_points:
        print(f"Lat: {lat}, Lon: {lon}, Temp: {temp}°C")

    # Save map and CSV
    visualize_on_map(CENTER_LAT, CENTER_LON, valid_points, avg_temp)

    with open("temperature_data.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Latitude", "Longitude", "Max Temperature (°C)"])
        writer.writerows(valid_points)

    print("🗂 Data written to temperature_data.csv")
    print("🗺 Map saved to temperature_map.html")



# Run the program
if __name__ == "__main__":
    analyze()