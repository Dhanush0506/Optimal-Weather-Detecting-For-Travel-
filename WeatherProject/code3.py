import numpy as np
def analyze():
    print("📡 Starting data collection...")
    temps, valid_points = collect_data()
    print(f"✅ Collected {len(valid_points)} valid points")

    if not temps:
        print("❌ No temperature data collected. Check API key, rate limits, or internet connection.")
        return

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

