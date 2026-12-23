# TWAP, VWAP and POV execution simulator (Python)

Simulates buying a large number of shares over one trading day with three execution strategies, then compares the prices they get.

| Strategy | How it splits the order |
|---|---|
| TWAP | Equal amounts over a chosen number of intervals |
| VWAP | In proportion to the volume traded each minute |
| POV | A fixed percentage of each minute's volume until the order is filled |

## Data

`data/AAPL.csv` holds one day of 1-minute AAPL prices and volumes from Yahoo Finance. `data/downloader.py` downloads the latest day (needs `yfinance`).

## Run it

```bash
pip install pandas numpy matplotlib
python main.py
```

It asks for the order size, the number of TWAP intervals and the POV rate (for example `0.05` for 5%), then prints each trade and saves charts in `plots/`.

## Example

Buying 1,000,000 shares with 390 TWAP intervals and a 5% POV rate. The market VWAP was 312.836.

| Strategy | Average price | Minutes used | Implementation shortfall |
|---|---|---|---|
| TWAP | 312.700 | 390 | $234,880 |
| VWAP | 312.836 | 390 | $371,394 |
| POV | 312.707 | 326 | $242,438 |

Implementation shortfall is the total cost minus the cost of buying everything at the first price of the day. This is a single day, so it does not show that one strategy is better.

## Structure

- `strategies/`: the three strategies and their shared base class
- `simulator/`: market replay and trade recording
- `utils/metrics.py`: average price, market VWAP, shortfall and participation rate
- `plots/`: charts

## Known limitations

- Orders fill at the minute's price with no market impact, spread or fees.
- VWAP uses the day's actual volume, which a real trader would not know in advance. A forecast volume curve would be more realistic.
- VWAP rounds each trade to whole shares, so the total can differ from the target by a few shares.
