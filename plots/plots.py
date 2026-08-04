from utils.metrics import PerformanceMetrics
from utils.metrics import Metrics
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
class Plotter:
  def __init__(self,market_data):
    self.market_data=market_data
  
  def _draw_market_price(self):
      x=np.arange(len(self.market_data))
      plt.plot(x,
               self.market_data["Price"],
               c='r',label="Price movements of the day"
               )
      plt.grid(True)
      plt.xlabel("TIME")
      plt.ylabel("PRICES")

  
  def plot_market_price(self):
    plt.figure(figsize=(10,7))
    self._draw_market_price()
    plt.grid(True)
    plt.legend()
    self._draw_market_price()
    plt.tight_layout()
    plt.savefig("plots/market_price.png")
    plt.show()

  def plot_execution(self,strategy_name,trades):
    plt.figure(figsize=(9,5))
    self._draw_market_price()
    times_seq = [trade.time for trade in trades]
    x=np.arange(len(times_seq))
    prices = [trade.price for trade in trades]
    plt.scatter(
      x,
      prices,
      label=strategy_name
    )
    plt.legend()
    plt.savefig(f"plots/{strategy_name}.png")
    plt.show()

  def compare_execution(self,twap_trades,vwap_trades):
    self.plot_market_price()
    times_1=[trade.time for trade in twap_trades]
    x_twap=np.arange(len(times_1))
    prices1=[trade.price for trade in twap_trades]
    plt.scatter(
      x_twap,
      prices1,
      label="TWAP",
      alpha=0.8
    )
    times_2=[trade.time for trade in vwap_trades]
    x_vwap=np.arange(len(times_2))
    prices2=[trade.price for trade in vwap_trades]
    plt.scatter(
      x_vwap,
      prices2,
      label="VWAP",
      alpha=0.8
    )
    plt.legend()
    plt.tight_layout()
    plt.savefig("plots/comparison.png")
    plt.show()

  def plot_volume(self):
    times=self.market_data["Time"]
    vol=self.market_data["Volume"]
    plt.figure(figsize=(15,7))
    plt.bar(times,vol,color='skyblue', edgecolor='black')
    plt.tight_layout()
    plt.savefig("plots/volume.png")
    plt.show()
    
  def compare_metrics(self,twap_metrics,vwap_metrics):
    plt.figure(figsize=(10, 5))

    strategies = ["TWAP", "VWAP"]
    shortfalls = [
        twap_metrics.implementation_shortfall,
        vwap_metrics.implementation_shortfall
    ]

    plt.bar(strategies, shortfalls)

    plt.title("Implementation Shortfall Comparison")
    plt.ylabel("Implementation Shortfall")
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig("plots/implementation_shortfall.png")
    plt.show()

    plt.figure(figsize=(6, 5))

    participation = [
        twap_metrics.participation_rate * 100,
        vwap_metrics.participation_rate * 100
    ]

    plt.bar(strategies, participation)

    plt.title("Participation Rate Comparison")
    plt.ylabel("Participation Rate (%)")
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig("plots/participation_rate.png")
    plt.show()
