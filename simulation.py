from agents import BidderAgent
from strategies import truthful_strategy, aggressive_strategy, conservative_strategy
from auctioneer import Auctioneer
import random

# def run_simulation():
#     bidders = [
#         BidderAgent(agent_id=1, valuation=100, budget=120, strategy=truthful_strategy),
#         BidderAgent(agent_id=2, valuation=90, budget=110, strategy=aggressive_strategy),
#         BidderAgent(agent_id=3, valuation=80, budget=100, strategy=conservative_strategy),
#         BidderAgent(agent_id=4, valuation=70, budget=90, strategy=truthful_strategy),
#     ]
#
#     auctioneer = Auctioneer(bidders)
#     winner, final_price = auctioneer.conduct_english_auction()
#
#     if winner:
#         print(f"\n🏆 Winner: Agent {winner.agent_id}")
#         print(f"Final Price: {final_price:.2f}")
#         print(f"Winner Valuation: {winner.valuation}")
#         print(f"Utility: {winner.valuation - final_price:.2f}")
#     else:
#         print("No winner")
#
# if __name__ == "__main__":
#     run_simulation()


# import random
#
# def run_simulation():
#     bidders = []
#
#     strategies = [
#         truthful_strategy,
#         aggressive_strategy,
#         conservative_strategy
#     ]
#
#     for i in range(4):
#         valuation = random.randint(60, 120)
#         budget = valuation + random.randint(10, 30)
#         strategy = random.choice(strategies)
#
#         bidders.append(
#             BidderAgent(
#                 agent_id=i+1,
#                 valuation=valuation,
#                 budget=budget,
#                 strategy=strategy
#             )
#         )
#
#     auctioneer = Auctioneer(bidders)
#     winner, final_price = auctioneer.conduct_english_auction()
#
#     if winner:
#         print(f"\n🏆 Winner: Agent {winner.agent_id}")
#         print(f"Final Price: {final_price:.2f}")
#         print(f"Winner Valuation: {winner.valuation}")
#         print(f"Utility: {winner.valuation - final_price:.2f}")
#     else:
#          print("No winner")
#
# if __name__ == "__main__":
#      run_simulation()
#


from coalition import Coalition

def run_simulation():
    # Coalition members
    bidder1 = BidderAgent(1, valuation=110, budget=130, strategy=truthful_strategy)
    bidder2 = BidderAgent(2, valuation=100, budget=120, strategy=truthful_strategy)

    coalition = Coalition([bidder1, bidder2])
    bidder1.coalition = coalition
    bidder2.coalition = coalition

    # Independent bidders
    bidder3 = BidderAgent(3, valuation=110, budget=130, strategy=truthful_strategy)
    bidder4 = BidderAgent(4, valuation=100, budget=120, strategy=truthful_strategy)

    bidders = [bidder1, bidder2, bidder3, bidder4]

    auctioneer = Auctioneer(bidders)
    winner, final_price = auctioneer.conduct_english_auction()

    if winner:
        print(f"\n🏆 Winner: Agent {winner.agent_id}")
        print(f"Final Price: {final_price:.2f}")

        if winner.coalition:
            utilities = coalition.distribute_utility(final_price)
            print("🤝 Coalition utilities:")
            for agent_id, utility in utilities.items():
                print(f"Agent {agent_id}: {utility:.2f}")
        else:
            print(f"Utility: {winner.valuation - final_price:.2f}")

if __name__ == "__main__":
     run_simulation()
