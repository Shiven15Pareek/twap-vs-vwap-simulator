import pandas as pd

class Market:
  def __init__(self,file_path):
    # loads market data form csv
    self.data=pd.read_csv(file_path)
    self.current_index=0

  def get_current_tick(self):
    # returns current market row
    if self.current_index>=len(self.data):
      return None
    
    return self.data.iloc[self.current_index]
  
  def next_tick(self):
    # moves to teh next tick
    self.current_index+=1

  def is_market_open(self):
    # returns true while data is left
    return self.current_index<len(self.data)
  
  def reset(self):
    # restart simulation
    self.current_index=0