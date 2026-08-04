from simulator.execution import ExecutionEngine
from simulator.market import Market

market=Market("data/sample_data.csv")
engine=ExecutionEngine()
while market.is_market_open():
  tick=market.get_current_tick()
  engine.execute_order(tick,100)
  market.next_tick()
cost=0
for i in engine.trades:
  cost=i["Cost"]+cost
  print(f"AAPL shares price:{i["Price"]} executed at quantity:{i['Quantity']} with cost:{cost}")

print(cost)
