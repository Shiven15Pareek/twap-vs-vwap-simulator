class ExecutionStrategy:
  def __init__(self,total_quantity):
    self.total_quantity=total_quantity
    self.current_index=0
    self.remaining_quantity=total_quantity
    self.executed_quantity=0


  def order_complete(self):
    if self.remaining_quantity==0:
      return True
    return False
  
  def update_execution(self, quantity):
        self.executed_quantity += quantity
        self.remaining_quantity -= quantity
        self.current_index+=1
  
  def get_order_size(self):
    pass
