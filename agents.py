import random

class Agent:
    def __init__(self, agent_id):
        self.agent_id = agent_id


class BidderAgent(Agent):
    def __init__(self, agent_id, valuation, budget, strategy, coalition=None):
        super().__init__(agent_id)
        self.valuation = valuation
        self.budget = budget
        self.strategy = strategy
        self.coalition = coalition

    #“Given the current auction price, how much should this agent bid?”
    def bid(self, current_price):
        #Checks whether the bidder belongs to a coalition
        if self.coalition:
            #“Am I allowed to bid at this price?”. only bidder with highest valuation is allowed to bid( done in allow_bid method)
            if not self.coalition.allow_bid(self, current_price):
                return 0 #Means no bid submitted this round because i am not allowed

        bid_amount = self.strategy(self, current_price)

        if bid_amount > self.budget:
            return 0

        return max(0, bid_amount)
