# MonteCarlo
A Python project that simulates possible future stock prices using a Monte Carlo method.

**What it does:** Nobody knows exactly where a stock price will go, but we can describe how it tends to move - 

**Drift:** the average direction the price moves over time (a small daily push)

**Volatility:** how big the random daily ups and downs usually are

Each simulated day, the price changes by the drift plus a random shock drawn from a normal distribution:

    tomorrow's price = today's price × (1 + drift + random shock)

Running this day after day gives one possible future, or path. The model repeats it many times to build a picture of the range of outcomes. That repetition is what makes it a Monte Carlo simulation.

**How it works:**

Generate a matrix of independent random shocks (rows = days, columns = separate simulations)

Convert each shock into a daily multiplier: 1 + drift + shock

Use a cumulative product (np.cumprod) down each column to turn multipliers into prices. Plot every simulation as its own line to see the spread of possible futures.

**Requirements:** Python 3, NumPy, Matplotlib

**Install the libraries with:** pip install numpy matplotlib

**How to run:** python MonteCarlo.py

**Settings you can change:**

| Setting | Meaning	| Default |
|---|---|---|
|start_price|Starting stock price|   100|
|drift	|Average daily return|	0.0003|
|volatility	|Typical size of daily shocks (standard deviation)|	0.01 |
|days|Number of trading days to simulate|	252 (about one year)|
|n_sims	|Number of simulated paths|	20|

**Limitations**

This is a simplified learning model. Real stock prices have more extreme moves than a normal distribution predicts, volatility changes over time, and past behavior doesn't guarantee future results. It isn't intended for making investment decisions.
