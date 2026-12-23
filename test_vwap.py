from simulator.market import Market
from strategies.vwap import VWAP

market = Market("data/sample_data.csv")
strategy=VWAP(
  total_quantity=1000,
  market_data=market.data
)
total=0
while True:
  qty=strategy.get_order_size()

  if qty==0:
    break

  print(qty)
  total+=qty
print(total)