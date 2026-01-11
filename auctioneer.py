class Auctioneer:
    def __init__(self, bidders, min_increment=1):
        self.bidders = bidders
        self.min_increment = min_increment
        self.current_price = 0
        self.winner = None

    def conduct_english_auction(self):
        active_bidders = self.bidders.copy()

        print("\n--- Auction Started ---")

        while active_bidders:
            bids = []

            #loop through all bidder
            #tell them current price, they will tell their bid
            #if offered price is greter than current price, then save it in bids array
            for bidder in active_bidders:
                bid = bidder.bid(self.current_price)
                if bid > self.current_price :
                    bids.append((bid, bidder))

            #if there is no new bid then ends the loop
            if not bids:
                break

            #sort bids array and pick highest bid
            bids.sort(key=lambda x: x[0], reverse=True)
            highest_bid, highest_bidder = bids[0]

            #current price will be set to highest bid for this round
            self.current_price = highest_bid
            self.winner = highest_bidder

            print(f"Highest Bid: {highest_bid:.2f} by Agent {highest_bidder.agent_id}")

            #It filters out bidders who are no longer willing or able to place a higher bid,
            # leaving only those who can continue competing.
            active_bidders = [
                bidder for bidder in active_bidders
                if bidder.bid(self.current_price + self.min_increment) > 0
            ]

        print("--- Auction Ended ---")
        return self.winner, self.current_price
