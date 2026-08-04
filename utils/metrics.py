from dataclasses import dataclass


@dataclass
class Metrics:
  implementation_shortfall: float
  participation_rate: float
  realized_execution_price: float
  market_vwap: float


class PerformanceMetrics:

  def __init__(self,trades,market_data):
    self.trades=trades
    self.market_data=market_data
  
  def total_quantity(self):
    return sum(trade.quantity for trade in self.trades)
  
  def total_cost(self):
    return sum(trade.cost for trade in self.trades)

  def realized_execution_price(self):
    if self.total_quantity==0:
      return 0
    return self.total_cost()/self.total_quantity()

  def market_vwap(self):
    total_value=(self.market_data["Price"]*self.market_data["Volume"]).sum()
    total_volume=self.market_data["Volume"].sum()
    return total_value/total_volume
  
  def price_difference(self):
    return (-(self.market_vwap())+(self.realized_execution_price()))

  def implementation_shortfall(self):
    total_qty=sum(trade.quantity for trade in self.trades)
    return self.total_cost()-((self.market_data["Price"][0])*total_qty)
  
  def participation_rate(self):
    return self.total_quantity()/sum(self.market_data["Volume"])


  


