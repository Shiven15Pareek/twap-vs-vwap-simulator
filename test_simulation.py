from simulator.market import Market
from simulator.execution import ExecutionEngine
from strategies.twap import TWAP
# loading the market data
market=Market("data/sample_data.csv")
# recording the executed orders
engine=ExecutionEngine()

strategy=TWAP(
  total_quantity=178320,
  total_intervals=58
)

while market.is_market_open() and not strategy.order_complete():
  tick=market.get_current_tick()
  shares=strategy.get_order_size()
  cost=shares*int(tick["Price"])
  engine.execute_order(tick,shares)
  print(F"{shares} of AAPL bought at {tick["Price"]} total cost: {cost}")
  market.next_tick()

print("*"*100)
for i in engine.trades:
  print(i)
