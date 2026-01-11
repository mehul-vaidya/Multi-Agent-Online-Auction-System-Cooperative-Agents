class Coalition:
    def __init__(self, members): #list of members who are part of coalition
        self.members = members
        self.max_valuation = max(m.valuation for m in members) #highest valuation among all members. how much max any member ready to pay
        #If valuations are [110, 100], coalition valuation = 110

    #Controls who is allowed to place a bid at a given moment.
    def allow_bid(self, bidder, current_price):
        """
        Only one coalition member is allowed to bid at a time
        """
        leader = max(self.members, key=lambda x: x.valuation)

        #Chooses the highest-valuation agent
        #Only this agent can bid for the coalition
        #Internal bidding wars
        #Driving the price up unnecessarily
        if bidder == leader and current_price < self.max_valuation:
            return True
        return False

    #Called after the auction ends, if the coalition wins. for Profit Sharing
    def distribute_utility(self, final_price):
        total_utility = self.max_valuation - final_price #utility means diff remaing cash after winning auction
        share = total_utility / len(self.members) #Utility is divided equally. Simple, fair, cooperative rule

        return {m.agent_id: share for m in self.members}
        # output is like { 1: 15.0, 2: 15.0 }
