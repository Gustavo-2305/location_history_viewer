import folium as fl
import json
import pandas as pd

from datetime import datetime
from folium.plugins import HeatMap

class Backend():
    """Generates the maps with the location data"""

    def __init__(self):
        try:
            with open("data/locations.json", "r", encoding="utf-8") as file:
                self.locations = json.load(file)
        except FileNotFoundError:
            self.locations = self._import_data()


    def _import_data(self):
        try:
            with open("data/raw_data.json", "r", encoding="utf-8") as file:
                raw_data = json.load(file)
            # self.inspect_data(location_data)
        except FileNotFoundError:
            print("Error: raw_data.json not found!")
            return None
        
        locations = []
        for segment in raw_data["semanticSegments"]:
            for point in segment.get("timelinePath", []):
                locations.append({
                    "point" : point["point"],
                    "time" : point["time"]
                })
        locations = self._parse_data(locations)

        with open("data/locations.json", "w", encoding="utf-8") as file:
            json.dump(locations, file, ensure_ascii=False, indent=2)
        return locations

    def _parse_data(self, locations):
        for item in locations:
            item["time"] = int(datetime.fromisoformat(item["time"]).timestamp())
            lat, lon = item["point"].replace("°", "").split(",")
            item["point"] = [float(lat.strip()), float(lon.strip())]
    
        return locations

    def _inspect_data(raw_data):
        print("Type: " + str(type(raw_data)))
        print("Keys: " + str(raw_data.keys()))

        print("\nsemanticSegments[0]: ")
        print("Type: " + str(type(raw_data["semanticSegments"][0])))
        print("Keys: " + str(raw_data["semanticSegments"][0].keys()))
        print("\nsemanticSegments[0]startTime[0]: " + str(raw_data["semanticSegments"][0]["startTime"][0]))
        print("semanticSegments[0]endTime[0]: " + str(raw_data["semanticSegments"][0]["endTime"][0]))
        print("semanticSegments[0]timelinePath[0]: " + str(raw_data["semanticSegments"][0]["timelinePath"][0]))

        print("\nrawSignals[0]: ")
        print("Type: " + str(type(raw_data["rawSignals"][0])))
        print("Keys: " + str(raw_data["rawSignals"][0].keys()))
        print("\nrawSignals[0]position[0]: " + str(raw_data["rawSignals"][0]["position"]))

        print("\nuserLocationProfile[0]: " + str(raw_data["userLocationProfile"]))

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

# map_jan2mar = get_map(locations, 1767225600, 1775001600)
# map_jan2mar.save("map_jan2mar.html")

# map_set2nov = get_map(locations, 1788220800, 1796083200)
# map_set2nov.save("map_set2nov.html")

backend = Backend()