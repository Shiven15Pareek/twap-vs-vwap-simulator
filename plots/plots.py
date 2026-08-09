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

  def compare_execution(self, twap_trades, vwap_trades, pov_trades):

    strategies = ["TWAP", "VWAP", "POV"]

    shortfalls = [
        twap_trades.implementation_shortfall,
        vwap_trades.implementation_shortfall,
        pov_trades.implementation_shortfall
    ]

    plt.figure(figsize=(10, 5))

    plt.bar(strategies, shortfalls)

    plt.title("Implementation Shortfall Comparison")
    plt.ylabel("Implementation Shortfall")

    plt.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    plt.savefig("plots/implementation_shortfall.png", dpi=300)
    plt.show()
    
    participation_rates = [
        twap_trades.participation_rate * 100,
        vwap_trades.participation_rate * 100,
        pov_trades.participation_rate * 100
    ]

    plt.figure(figsize=(10, 5))

    plt.bar(strategies, participation_rates)

    plt.title("Participation Rate Comparison")
    plt.ylabel("Participation Rate (%)")

    plt.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    plt.savefig("plots/participation_rate.png", dpi=300)
    plt.show()
  # def plot_volume(self):
  #   times=self.market_data["Time"]
  #   vol=self.market_data["Volume"]
  #   plt.figure(figsize=(15,7))
  #   plt.bar(times,vol,color='skyblue', edgecolor='black')
  #   plt.tight_layout()
  #   plt.savefig("plots/volume.png")
  #   plt.show()
  def plot_volume(self):
    times = self.market_data["Time"]
    vol = self.market_data["Volume"]

    plt.figure(figsize=(15, 7))

    # Volume bars
    plt.bar(
        range(len(vol)),
        vol,
        alpha=0.6,
        edgecolor="black",
        label="Market Volume"
    )

    # 20-period rolling average volume
    rolling_volume = vol.rolling(20).mean()

    plt.plot(
        range(len(vol)),
        rolling_volume,
        linewidth=2,
        label="20-Minute Average Volume"
    )

    # Show only ~10 time labels
    step = max(1, len(times) // 10)

    positions = list(range(0, len(times), step))

    plt.xticks(
        positions,
        [str(times.iloc[i]) for i in positions],
        rotation=45
    )

    # Format y-axis as K / M
    def format_volume(x, pos):
        if x >= 1_000_000:
            return f"{x / 1_000_000:.1f}M"
        elif x >= 1_000:
            return f"{x / 1_000:.0f}K"
        return f"{x:.0f}"

    plt.gca().yaxis.set_major_formatter(
        plt.FuncFormatter(format_volume)
    )

    plt.title("Intraday Trading Volume")
    plt.xlabel("Time")
    plt.ylabel("Volume")

    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.legend()

    plt.tight_layout()
    plt.savefig("plots/volume.png", dpi=300)
    plt.show()
    
  def compare_metrics(self, twap_metrics, vwap_metrics, pov_metrics):

    strategies = ["TWAP", "VWAP", "POV"]
    plt.figure(figsize=(10, 5))

    shortfalls = [
        twap_metrics.implementation_shortfall,
        vwap_metrics.implementation_shortfall,
        pov_metrics.implementation_shortfall
    ]

    plt.bar(strategies, shortfalls)

    plt.title("Implementation Shortfall Comparison")
    plt.ylabel("Implementation Shortfall")

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig("plots/implementation_shortfall.png")
    plt.show()
    plt.figure(figsize=(10, 5))

    participation = [
        twap_metrics.participation_rate * 100,
        vwap_metrics.participation_rate * 100,
        pov_metrics.participation_rate * 100
    ]

    plt.bar(strategies, participation)

    plt.title("Participation Rate Comparison")
    plt.ylabel("Participation Rate (%)")

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig("plots/participation_rate.png")
    plt.show()