from agents.planner_agent import PlannerAgent
from agents.listing_agent import ListingAgent
from agents.negotiation_agent import NegotiationAgent
from agents.recommendation_agent import RecommendationAgent


class HomeHunterOrchestrator:

    def __init__(self):
        self.planner = PlannerAgent()
        self.listing = ListingAgent()
        self.negotiation = NegotiationAgent()
        self.recommendation = RecommendationAgent()

    def run(self, user_request):

        planner_result = self.planner.plan(user_request)

        listings = self.listing.get_listings(planner_result)

        negotiation = self.negotiation.evaluate(
            listings,
            planner_result["budget"]
        )

        recommendation = self.recommendation.generate(
            planner_result,
            listings,
            negotiation
        )

        # Safety normalization (handles both string and dict cases)
        if isinstance(recommendation, str):
            import json
            recommendation = json.loads(recommendation)

        return {
            "status": "success",
            "input": user_request,
            "result": {
                "planner": planner_result,
                "listings": listings,
                "negotiation": negotiation,
                "recommendation": recommendation
            }
        }
