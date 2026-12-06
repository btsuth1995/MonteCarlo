import numpy as np
import matplotlib.pyplot as plt

names = ["HOME", "GROW", "BOND", "MINE", "MMKT"]
years = 20
steps_per_year = 48
n_steps = years * steps_per_year
n_sims = 10_000
start_price = np.array([10, 10, 10, 10, 10])
investment_dollars = 500_000

drift = np.array([0.085, 0.13, 0.045, 0.06, 0.02])
step_drift = (1 + drift)**(1/steps_per_year) - 1
volatility = np.array([0.18, 0.30, 0.08, 0.16, 0.01])
step_vol = volatility / np.sqrt(steps_per_year)
corr = np.array([[1.0, 0.7, 0.4, 0.1, 0.0],
                 [0.7, 1.0, 0.28, 0.07, 0.0],
                 [0.4, 0.28, 1.0, 0.04, 0.0],
                 [0.1, 0.07, 0.04, 1.0, 0.0],
                 [0.0, 0.0, 0.0, 0.0, 1]])
cov = np.outer(step_vol, step_vol) * corr

shocks = np.random.multivariate_normal(np.zeros(5), cov, size = (n_steps, n_sims))

step_factors = 1 + step_drift + shocks

prices = start_price * np.cumprod(step_factors, axis = 0)

def success_prob(weights):
    shares = investment_dollars * weights / start_price
    final_values = (prices[-1] * shares).sum(axis = 1)
    return (final_values >= 1_500_000).mean()

best_prob = 0
best_weights = None

for trial in range(5000):
    w = np.random.random(5)
    w = w / w.sum()
    p = success_prob(w)
    if p > best_prob:
        best_prob = p
        best_weights = w

print(best_prob)
print(best_weights)

# portfolio = etfs.sum(axis = 2)

# percent_success = (portfolio[-1] >= 1_500_000).mean()
# print(percent_success)

# plt.plot(portfolio[:, :100])
# plt.axhline(1_500_000, color = 'black', linestyle = "--")
# plt.title("Portfolio Paths")
# plt.xlabel("Year")
# plt.ylabel("Price ($)")
# plt.show()