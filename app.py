import json
import pandas as pd
from datetime import datetime
import folium as fl
from folium.plugins import HeatMap

def extract_json():
    with open("timeline.json", "r", encoding="utf-8") as file:
        location_data = json.load(file)
    # inspect_data(location_data)

    locations = []

    for segment in location_data["semanticSegments"]:
        for point in segment.get("timelinePath", []):
            locations.append({
                "point" : point["point"],
                "time" : point["time"]
            })

    return prep_data(locations)

def inspect_data(location_data):
    print("Type: " + str(type(location_data)))
    print("Keys: " + str(location_data.keys()))

    print("\nsemanticSegments[0]: ")
    print("Type: " + str(type(location_data["semanticSegments"][0])))
    print("Keys: " + str(location_data["semanticSegments"][0].keys()))
    print("\nsemanticSegments[0]startTime[0]: " + str(location_data["semanticSegments"][0]["startTime"][0]))
    print("semanticSegments[0]endTime[0]: " + str(location_data["semanticSegments"][0]["endTime"][0]))
    print("semanticSegments[0]timelinePath[0]: " + str(location_data["semanticSegments"][0]["timelinePath"][0]))

    print("\nrawSignals[0]: ")
    print("Type: " + str(type(location_data["rawSignals"][0])))
    print("Keys: " + str(location_data["rawSignals"][0].keys()))
    print("\nrawSignals[0]position[0]: " + str(location_data["rawSignals"][0]["position"]))

    print("\nuserLocationProfile[0]: " + str(location_data["userLocationProfile"]))

def prep_data(locations):
    for item in locations:
        item["time"] = int(datetime.fromisoformat(item["time"]).timestamp())

        lat, lon = item["point"].replace("°", "").split(",")
        item["point"] = [float(lat.strip()), float(lon.strip())]

    return locations

# locations = extract_json()

# with open("points.json", "w", encoding="utf-8") as file:
#     json.dump(locations, file, ensure_ascii=False, indent=2)

with open("points.json", "r", encoding="utf-8") as file:
    locations = json.load(file)

def get_coords(locations, start, end):
    """start, end are the timestamps at the boundary defining the period, use unix time"""
    coords = []

    for item in locations:
        if item["time"] >= start and item["time"] <= end:
            coords.append(item["point"])

    return coords

def get_map(locations, start, end):
    coords = get_coords(locations, start, end)

    map = fl.Map(
        location=coords[0],
        zoom_start=15
    )

    HeatMap(
        coords,
        radius=10,
        blur=5,
        min_opacity=0.3,
        gradient = {
            0.2: 'blue',
            0.4: 'cyan',
            0.6: 'lime',
            0.8: 'yellow',
            1.0: 'red'
        }
    ).add_to(map)

    return map

map_jan2mar = get_map(locations, 1767225600, 1775001600)
map_jan2mar.save("map_jan2mar.html")

map_set2nov = get_map(locations, 1788220800, 1796083200)
map_set2nov.save("map_set2nov.html")