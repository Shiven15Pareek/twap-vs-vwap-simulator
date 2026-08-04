from strategies.twap import TWAP

twap=TWAP(
  total_intervals=10,
  total_quantity=1003
)
shares=0
for _ in range(twap.total_intervals):
  value=twap.get_order_size()
  print(value)
  shares+=value
