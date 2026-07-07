from tools.property_search import PropertySearchTool


class ListingAgent:

    def __init__(self):
        self.search_tool = PropertySearchTool()

    def get_listings(self, planner_data):
        # Extract budget safely supporting both numeric/string and dictionary shapes
        budget_val = planner_data["budget"]
        if isinstance(budget_val, dict):
            budget = int(budget_val.get("max_price") or budget_val.get("price") or list(budget_val.values())[0])
        elif isinstance(budget_val, str):
            budget = int("".join(filter(str.isdigit, budget_val)))
        else:
            budget = int(budget_val)

        # Extract property type safely supporting both string and dictionary shapes
        property_type_val = planner_data["property_type"]
        if isinstance(property_type_val, dict):
            property_type = str(property_type_val.get("type") or property_type_val.get("property_type") or list(property_type_val.values())[0])
        else:
            property_type = str(property_type_val)

        listings = self.search_tool.search(
            budget,
            property_type
        )

        listings = sorted(
            listings,
            key=lambda x: (
                x["school_score"],
                x["transit_score"]
            ),
            reverse=True
        )

        return listings
