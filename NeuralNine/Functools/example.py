from functools import partial
import yfinance as yf
import pandas as pd


# ==================================================
# FUNCTION DEFINITION
# ==================================================

# Function to download historical stock data.
# ticker: stock symbol (AAPL, TSLA, GS...)
# start: beginning of the date range.
# end: ending of the date range.

def get_stock_data(ticker, start, end):

    # Download stock data from Yahoo Finance.
    # auto_adjust=True adjusts prices for dividends and stock splits.
    data = yf.download(ticker, start=start, end=end, auto_adjust=True)

    # Return the downloaded stock data.
    return data


# ==================================================
# 1. GET APPLE STOCK DATA
# ==================================================

print("\n" + "=" * 60)
print("1. APPLE STOCK DATA (AAPL)")
print("=" * 60)

# Download Apple stock data between January 2018 and January 2019.
stock_data = get_stock_data("AAPL", "2018-01-01", "2019-01-01")

# Display the results.
print(stock_data)


# ==================================================
# 2. USING PARTIAL() WITH APPLE
# ==================================================

print("\n" + "=" * 60)
print("2. USING PARTIAL() WITH APPLE (AAPL)")
print("=" * 60)

# Create a new function with the ticker fixed to AAPL.
# We no longer need to specify the ticker when calling the function.
get_apple_data = partial(get_stock_data, 'AAPL')

# Only the start and end dates are required.
print(get_apple_data("2018-01-01", "2019-01-01"))


# ==================================================
# 3. USING PARTIAL() WITH TESLA
# ==================================================

print("\n" + "=" * 60)
print("3. USING PARTIAL() WITH TESLA (TSLA)")
print("=" * 60)

# Create a new function with the ticker fixed to TSLA.
get_tsla_data = partial(get_stock_data, 'TSLA')

# Download Tesla stock data using the predefined ticker.
print(get_tsla_data("2018-01-01", "2019-01-01"))


# ==================================================
# 4. FIXING THE START DATE WITH PARTIAL()
# ==================================================

print("\n" + "=" * 60)
print("4. FIXING THE START DATE (2018-01-01)")
print("=" * 60)

# Fix the start argument to January 1st, 2018.
# The ticker and end date will still be specified when calling the function.
get_stock_data_from2018 = partial(get_stock_data, start="2018-01-01")

# Download Facebook stock data from 2018 to 2020.
# FB is the historical ticker for Meta Platforms.
print(get_stock_data_from2018(ticker="META", end="2020-01-01"))


# ==================================================
# 5. FIXING BOTH START AND END DATES WITH PARTIAL()
# ==================================================

print("\n" + "=" * 60)
print("5. FIXING BOTH DATES (2018-2020)")
print("=" * 60)

# Fix both the start and end arguments.
# Only the ticker will be required when calling this function.
get_stock_data_from2018_to2020 = partial(get_stock_data, start="2018-01-01", end="2020-01-01")

# Download Goldman Sachs (GS) stock data.
print(get_stock_data_from2018_to2020("GS"))


# ==================================================
# END OF PROGRAM
# ==================================================

print("\n" + "=" * 60)
print("END OF PROGRAM - ALL DATA DOWNLOADED")
print("=" * 60)
