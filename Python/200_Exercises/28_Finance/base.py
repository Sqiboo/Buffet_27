#Run "pip install yfinance" in a terminal

import yfinance as yf

tick = ["AAPL", "RIOT", "MSFT", "NVDA", "GOOGL", "AMZN", "RACE", "HMC", "AMD", "MRVl"]

print(tick[0])
print(tick[1])
print(tick[2])
print(tick[3])
print(tick[4])
print(tick[5])
print(tick[6])
print(tick[7])
print(tick[8])
print(tick[9])

comp = input("Choose a stock: ")



for i in range(0,10):
    stock = yf.Ticker(tick{comp})
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info


    print(info["longName"])
    print(info["website"])
    print(tick[i]+" Current Price:", current_price)







