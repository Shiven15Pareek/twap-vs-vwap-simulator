from strategies.base import ExecutionStrategy
# prioritizes participation_rate over the completion of order quantity
class POV(ExecutionStrategy):
  def __init__(self,total_quantity,market_data,participation_rate):
    super().__init__(total_quantity)

    self.market_data=market_data
    self.participation_rate=participation_rate

  def get_order_size(self):
    if self.remaining_quantity==0:
      return 0
    if self.current_index>=len(self.market_data):
      return 0

    quantity=round(self.market_data.iloc[self.current_index]['Volume']*self.participation_rate)
    quantity=min(quantity,self.remaining_quantity)

    self.update_execution(quantity)

    return quantity

  def order_complete(self):
    return super().order_complete()
