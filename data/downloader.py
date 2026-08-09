import yfinance as yf
import pandas as pd

def download_data(ticker,interval="1m",period="1d"):
  df=yf.download(tickers=ticker,interval=interval,period=period,auto_adjust=True,group_by="ticker",multi_level_index=False)
  df.drop(['High','Open','Low'],axis=1,inplace=True)
  df['Time']=df.index.tz_convert("America/New_York").strftime('%H:%M')
  df.set_index('Time',inplace=True)
  df=df.rename(columns={'Close':'Price'})
  df.to_csv(f"data/{ticker}.csv")

download_data("AAPL")
