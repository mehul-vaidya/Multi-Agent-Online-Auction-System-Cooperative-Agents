import random

def truthful_strategy(agent, current_price):
    """
    Bids true valuation (dominant strategy in second-price auctions)
    """
    if current_price < agent.valuation:
        return agent.valuation
    return 0


def aggressive_strategy(agent, current_price):
    """
    Overbids slightly to increase winning chance
    """
    if current_price < agent.valuation:
        # return min(agent.budget, agent.valuation * 1.2)
        return min(agent.budget, agent.valuation)
    return 0


def conservative_strategy(agent, current_price):
    """
    Bids cautiously below valuation
    """
    if current_price < agent.valuation:
        return agent.valuation * 0.8
    return 0
