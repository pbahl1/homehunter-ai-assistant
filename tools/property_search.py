import json
from pathlib import Path


class PropertySearchTool:

    def search(self, budget, property_type):
        data_path = Path("data/sample_properties.json")

        with open(data_path, "r") as f:
            properties = json.load(f)

        results = []

        for property in properties:
            if (
                property["price"] <= budget
                and property["property_type"] == property_type.lower()
            ):
                results.append(property)

        return results
