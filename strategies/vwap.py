from strategies.base import ExecutionStrategy
class VWAP(ExecutionStrategy):
  def __init__(self,total_quantity,market_data):

    super().__init__(total_quantity)
    self.market_data=market_data

    self.total_market_volume=market_data["Volume"].sum()

  def get_order_size(self):
    if self.current_index>=len(self.market_data):
      return 0
    
    current_volume=self.market_data.iloc[self.current_index]["Volume"]
    fraction=current_volume/self.total_market_volume 
    quantity=round(fraction*self.total_quantity)
    self.update_execution(quantity)
    return quantity
  
  def order_complete(self):
    return super().order_complete()

