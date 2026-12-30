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
            self.locations = []
            self.locations = self._import_data()

        self.map_center = [-22.40319, -45.53479]
        self.map_zoom = 15

    def _import_data(self):
        try:
            with open("data/raw_data.json", "r", encoding="utf-8") as file:
                raw_data = json.load(file)
            # self.inspect_data(location_data)
        except FileNotFoundError:
            print("Error: raw_data.json not found!")
            return None
        for segment in raw_data["semanticSegments"]:
            for point in segment.get("timelinePath", []):
                self.locations.append({
                    "point" : point["point"],
                    "time" : point["time"]
                })
        self._parse_data()
        with open("data/locations.json", "w", encoding="utf-8") as file:
            json.dump(self.locations, file, ensure_ascii=False, indent=2)

    def _parse_data(self):
        for item in self.locations:
            item["time"] = int(datetime.fromisoformat(item["time"]).timestamp())
            lat, lon = item["point"].replace("°", "").split(",")
            item["point"] = [float(lat.strip()), float(lon.strip())]

    def _inspect_data(self, raw_data):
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

    def _get_coords(self, start, end):
        """start, end are the timestamps at the boundary defining the period, use unix time"""
        coords = []
        for item in self.locations:
            if item["time"] >= start and item["time"] <= end:
                coords.append(item["point"])
        return coords

    def reload_data(self):
        self.locations = self._import_data()

    def get_map(self, start, end):
        coords = self._get_coords(start, end)

        map = fl.Map(
            location=self.map_center,
            zoom_start=self.map_zoom
        )

        HeatMap(
            coords,
            radius=10,
            blur=5,
            min_opacity=0.3,
            gradient={
                0.2: '#00008B',
                0.4: '#0000FF',
                0.6: '#4169E1',
                0.8: '#FF6666',
                1.0: '#FF0000'
            }
        ).add_to(map)
        return map

    def update_pos(self, map_center, map_zoom):
        self.map_center = [
            map_center["lat"],
            map_center["lng"]
        ]
        self.map_zoom = map_zoom

def _get_unix(month):
    timestamps = {
    "Jan/2026": 1767236400,
    "Fev":      1769914800,
    "Mar":      1772334000,
    "Abr":      1775012400,
    "Mai":      1777604400,
    "Jun":      1780282800,
    "Jul":      1782874800,
    "Ago":      1785553200,
    "Set":      1788231600,
    "Out":      1790823600,
    "Nov":      1793502000,
    "Dez":      1796094000,
    "Jan/2027": 1798772400
    }

    return timestamps[month]

# backend = Backend()

# sample_map = backend.get_map(1767225600, 1796083200)
# sample_map.save("output/sample_map.html")