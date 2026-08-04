from simulator.market import Market
market=Market("data/sample_data.csv")

while market.is_market_open():
  tick=(market.get_current_tick())

  print(tick["Time"],
        tick["Price"],
        tick["Volume"])
  market.next_tick()

market.reset()