import numpy as np
import matplotlib.pyplot as plt

start_price = 100
drift = 0.0003
volatility = 0.01
days = 252
n_sims = 100

shocks = np.random.normal(0, volatility, size = (days, n_sims))

daily_factors = 1 + drift + shocks

paths = start_price * np.cumprod(daily_factors, axis = 0)

plt.plot(paths)
plt.axhline(start_price, color = 'black', linestyle = "--")
plt.title(f"{n_sims} simulated price paths")
plt.xlabel("Trading Day")
plt.ylabel("Price ($)")
plt.show()