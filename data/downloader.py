import yfinance as yf
import pandas as pd

def download_data(ticker,interval="5m",period="1d"):
  df=yf.download(tickers=ticker,interval=interval,period=period,auto_adjust=False,group_by="column")
  df.to_csv("data/sample_data.csv")
  df=pd.read_csv("data/sample_data.csv")
download_data("AAPL")
