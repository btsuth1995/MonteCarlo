# MonteCarlo
A Python project with two Monte Carlo simulations: possible future stock prices and a passive 5 ETF portfolio. 

**Requirements:** Python 3, NumPy, Matplotlib

**Install the libraries with:** pip install numpy matplotlib

## Program 1" Stock price simulation (MonteCarlo.py)

Run with 'python MontCarlo.py'

**What it does:** Nobody knows exactly where a stock price will go, but we can describe how it tends to move - 

**Drift:** the average direction the price moves over time (a small daily push)

**Volatility:** how big the random daily ups and downs usually are

Each simulated day, the price changes by the drift plus a random shock drawn from a normal distribution:

    tomorrow's price = today's price × (1 + drift + random shock)

Running this day after day gives one possible future, or path. The model repeats it many times to build a picture of the range of outcomes. That repetition is what makes it a Monte Carlo simulation.

**How it works:**

1. Generate a matrix of independent random shocks (rows = days, columns = separate simulations)
2. Convert each shock into a daily multiplier: 1 + drift + shock
3. Use a cumulative product (np.cumprod) down each column to turn multipliers into prices. 
4. Plot every simulation as its own line to see the spread of possible futures.

**Settings you can change:**

| Setting | Meaning	| Default |
|---|---|---|
|start_price|Starting stock price|   100|
|drift	|Average daily return|	0.0003|
|volatility	|Typical size of daily shocks (standard deviation)|	0.01 |
|days|Number of trading days to simulate|	252 (about one year)|
|n_sims	|Number of simulated paths|	20|

## Program 2: Passive Portfolio (pm_1.py)

Run with: 'python pm_1.py'

Simulates a $500,000 portfolio split across 5 ETFs over 20 years, and estimates the chance of reaching a $1.5 million retirement target.

| ETF | Asset class | Average return | Volatility |
|---|---|---|---|
| HOME | Domestic equity | 8.5% | 18% |
| GROW | Emerging markets equity | 13.0% | 30% |
| BOND | Domestic debt | 4.5% | 8% |
| MINE | Global commodities | 6.0% | 16% |
| MMKT | Money market | 2.0% | 1% |

**How it works:**

1. Simulates correlated ETF prices (48 steps per year, 20 years) using a multivariate normal distribution
2. Scores any set of portfolio weights by the share of simulations that end at or above $1.5M
3. Tries thousands of random portfolios and keeps the one with the highest chance of success

**Result:** the best portfolios have about a 65% chance of reaching the target, with nearly all money in HOME, GROW and MINE and almost none in BOND or MMKT. Low-correlation MINE helps through diversification, even with a lower return.

## Limitations

These are simplified learning models. Real stock prices have more extreme moves than a normal distribution predicts, volatility changes over time, and past behavior doesn't guarantee future results. It isn't intended for making investment decisions.
