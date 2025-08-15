import yfinance as yf
from make_graph import make_graph  # make_graph must be in the same folder

# Download GameStop stock data
gme_data = yf.download('GME')
gme_data.reset_index(inplace=True)

# Plot the graph
make_graph(gme_data, "GameStop Stock Closing Prices Over Time")
