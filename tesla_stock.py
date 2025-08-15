import yfinance as yf

# Download Tesla stock data
tesla_data = yf.download('TSLA')

# Reset the index to make 'Date' a column
tesla_data.reset_index(inplace=True)

# Print the first 5 rows of the dataframe
print(tesla_data.head())
input("Press Enter to exit...")

