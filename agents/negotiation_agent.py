class NegotiationAgent:
    def __init__(self):
        pass

    def evaluate(self, listings, budget):
        """
        Adds negotiation strategy to each listing
        """
        # Convert budget to string or extract numeric value safely
        if isinstance(budget, dict):
            price_val = budget.get("max_price") or budget.get("price") or list(budget.values())[0]
            budget_str = str(price_val)
        else:
            budget_str = str(budget)

        max_budget = int("".join(filter(str.isdigit, budget_str)))

        results = []

        for property in listings:
            price = property["price"]

            # simple negotiation logic
            if price > max_budget * 0.95:
                offer = int(price * 0.92)  # aggressive negotiation
                strategy = "High competition area — start lower offer"
            elif price > max_budget * 0.8:
                offer = int(price * 0.95)
                strategy = "Moderate negotiation possible"
            else:
                offer = int(price * 0.97)
                strategy = "Good deal — small negotiation buffer"

            results.append({
                "property": property.get("name") or f"Property in {property.get('city')} (ID: {property.get('id')})",
                "listed_price": price,
                "recommended_offer": offer,
                "strategy": strategy
            })

        return results
