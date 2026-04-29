import random

def get_sensor_data():
    return {
        "Soil_Type": random.choice(["Clay", "Sandy", "Loamy", "Silt"]),
        "Soil_pH": round(random.uniform(5.5, 8.0), 2),
        "Soil_Moisture": round(random.uniform(10, 60), 2),
        "Organic_Carbon": round(random.uniform(0.3, 1.5), 2),
        "Electrical_Conductivity": round(random.uniform(0.1, 1.0), 2),
        "Temperature_C": round(random.uniform(15, 40), 2),
        "Humidity": round(random.uniform(30, 90), 2),
        "Rainfall_mm": round(random.uniform(0, 100), 2),
        "Sunlight_Hours": round(random.uniform(4, 12), 2),
        "Wind_Speed_kmh": round(random.uniform(0, 20), 2),
        "Crop_Type": random.choice(["Wheat", "Rice", "Maize", "Cotton", "Sugarcane", "Potato"]),
        "Crop_Growth_Stage": random.choice(["Sowing", "Vegetative", "Flowering", "Harvest"]),
        "Season": random.choice(["Kharif", "Rabi", "Zaid"]),
        "Irrigation_Type": random.choice(["Drip", "Sprinkler", "Canal", "Rainfed"]),
        "Water_Source": random.choice(["Groundwater", "River", "Rainwater", "Reservoir"]),
        "Field_Area_hectare": round(random.uniform(0.5, 10), 2),
        "Mulching_Used": random.choice(["Yes", "No"]),
        "Previous_Irrigation_mm": round(random.uniform(0, 100), 2),
        "Region": random.choice(["North", "South", "East", "West", "Central"])
    }