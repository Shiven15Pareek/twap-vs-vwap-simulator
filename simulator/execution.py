from simulator.market import Market
from dataclasses import dataclass

@dataclass(frozen=True)
class Trade:
  time: str
  price: float
  quantity: int
  cost: float

class ExecutionEngine:
  def __init__(self):
    #  keeping the executed orders record
    self.trades=[]
    self.total_cost=0
    self.total_quantity=0

  def execute_order(self,tick,quantity):
    # execute the current quantity at the current market price
    # use tick instead of market as we are not sure where the data comes from API/Bloomberg/csv
    # trade={
    #   "Time":tick["Time"],
    #   "Price":tick["Price"],
    #   "Quantity":quantity,
    #   "Cost":int(quantity)*int(tick["Price"])
    # }
    trade=Trade(
      time=str(tick["Time"]),
      price=float(tick["Price"]),
      quantity=int(quantity),
      cost=float(quantity)*float(tick["Price"])
    )
    self.total_cost+=trade.cost
    self.trades.append(trade)
    self.total_quantity+=int(trade.quantity)
    return trade

  def get_trade_history(self):
    return self.trades
  
  def get_cost(self):
    return self.total_cost