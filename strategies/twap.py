from strategies.base import ExecutionStrategy
class TWAP(ExecutionStrategy):
  def __init__(self,total_quantity,total_intervals):

    super().__init__(total_quantity)
    self.total_intervals=total_intervals

    self.remaining_intervals=total_intervals
  
  def get_order_size(self):
    #  getting the order size
    if self.remaining_quantity==0:
      return 0
    if self.remaining_intervals==1:
      quantity=self.remaining_quantity
    else:
      quantity=self.remaining_quantity//self.remaining_intervals
    
    self.update_execution(quantity)
    self.remaining_intervals-=1
    return quantity
  
  def order_complete(self):
     return super().order_complete()