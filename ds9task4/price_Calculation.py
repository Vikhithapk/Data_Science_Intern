import numpy as np
prices = np.array([100, 250, 400, 150, 300])
print("Base Prices:", prices)
tax_rate = 0.10
price_with_tax = prices + (prices * tax_rate)
print("\nPrices after tax:", price_with_tax)
discount_rate = 0.05
discounted_prices = price_with_tax.copy()
discounted_prices[price_with_tax > 200] -= price_with_tax[price_with_tax > 200] * discount_rate
print("\nFinal Prices after discount:", discounted_prices)
print("\nAverage Final Price:", np.mean(discounted_prices))
print("Highest Final Price:", np.max(discounted_prices))
print("Lowest Final Price:", np.min(discounted_prices))
