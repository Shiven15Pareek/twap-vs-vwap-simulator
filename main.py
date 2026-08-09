from simulator.market import Market
from simulator.execution import ExecutionEngine
from strategies.twap import TWAP
from strategies.vwap import VWAP
from strategies.pov import POV
from simulator.execution import Trade
from utils.metrics import PerformanceMetrics
from utils.metrics import Metrics
from plots.plots import Plotter

def run_simulation(strategy,market):
  
  engine=ExecutionEngine()
  while market.is_market_open() and not strategy.order_complete():
    tick=market.get_current_tick()
    qty=strategy.get_order_size()
    shares_info=engine.execute_order(tick,qty)
    market.next_tick()
    print(f"{shares_info.quantity} shares bought at {shares_info.price} with total cost: {engine.total_cost}")
    print("*"*100)
  metrics=PerformanceMetrics(
  trades=engine.get_trade_history(),
  market_data=market.data
  )
  execution_metrics=Metrics(
    implementation_shortfall=metrics.implementation_shortfall(),
    participation_rate=metrics.participation_rate(),
    realized_execution_price=metrics.realized_execution_price(),
    market_vwap=metrics.market_vwap()
  )
  return execution_metrics,metrics
  # print(f"Total quantity of shares: {metrics.total_quantity()}")
  # print(f"Total cost of all executions: {metrics.total_cost()}")
  # print(f"Average cost of execution for average participants: {metrics.realized_execution_price()}")
  # print(f"Market vwap benchmarks: {metrics.market_vwap()}")
  # print(f"Price difference: {metrics.price_difference()}")

strategies=["TWAP","VWAP","POV"]
buy_qty=int(input("Enter the quantity to be bought: "))
for i in strategies:
  if i=="TWAP":
    
    market=Market("data/AAPL.csv")
    buy_intervals=int(input("Enter the number of intervals: "))
    strategy=TWAP(total_quantity=buy_qty,
                  total_intervals=buy_intervals)
    exe_metrics_twap,metrics_twap=run_simulation(strategy,market)


  elif i=="VWAP":
    
    market=Market("data/AAPL.csv")
    strategy=VWAP(total_quantity=buy_qty,
                  market_data=market.data)
    exe_metrics_vwap,metrics_vwap=run_simulation(strategy,market)

  elif i=="POV":
    market=Market("data/AAPL.csv")
    participation_rate = float(
        input("Enter POV participation rate in decimals: ")
    )
    strategy=POV(total_quantity=buy_qty,market_data=market.data,participation_rate=0.05,)
    exe_metrics_pov,metrics_pov = run_simulation(
        strategy,
        market
    )

# plotting the results
plotter=Plotter(market.data)
plotter.plot_market_price()
plotter.plot_volume()
plotter.compare_metrics(exe_metrics_twap,exe_metrics_vwap,exe_metrics_pov)
plotter.compare_execution(metrics_twap,metrics_vwap,metrics_pov)


