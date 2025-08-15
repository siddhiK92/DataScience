import yfinance as yf
from make_graph import make_graph  # import your graph function

# Download Tesla stock data
tesla_data = yf.download('TSLA')
tesla_data.reset_index(inplace=True)

# Plot the graph
make_graph(tesla_data, "Tesla Stock Closing Prices Over Time")
