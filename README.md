#### Built a multi-agent online auction system with autonomous bidder agents using game-theoretic strategies, simulating competitive and cooperative behaviors in a distributed AI environment.
#### Enhancement for Coalition / cooperative agents is done in this project

#### Coalition agents cooperate by sharing information and coordinating bidding decisions.
#### Only one agent bids on behalf of the coalition, preventing internal competition and 
#### reducing auction prices, thereby maximizing collective utility in a multi-agent system.


###### strategies.py contain three strategy
- 1.bid at fair price
- 2.bid at slightly lower price
- 3.bid at slightly higher price

###### agents.py 
- contains bidding agent which bid and output price as per stategy passed to him

###### auctioneer.py 
- contains auctioneer who takes bids from bidder and perform auction process

###### coalition.py
- we pass list of member who are part of coalition. 

###### simulation.py 
- create four bidder with  price , budget and strategy and call auctioner


###### how to run
- python simulation.py

##### result
- Agent 1,2 are in coalition. agent 3,4 are independent. 
- Agent 1 and 3 has same parameter. 
- Agent 2 and 4 has same parameter.
- still always agent 1 {in coalition with 2 wins}
![img.png](img.png)
