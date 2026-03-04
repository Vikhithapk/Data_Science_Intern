import numpy as np

sales = np.array([
    [200, 220, 250, 270],   # Region 1
    [180, 210, 240, 260],   # Region 2
    [300, 320, 330, 350]    # Region 3
])
print("Sales Data:\n", sales)
total_per_region = np.sum(sales, axis=1)
print("\nTotal sales per region:")
for i, total in enumerate(total_per_region, start=1):
    print(f"Region {i}: {total}")
avg_per_month = np.mean(sales, axis=0)
print("\nAverage sales per month:")
for i, avg in enumerate(avg_per_month, start=1):
    print(f"Month {i}: {avg:.2f}")
best_region_index = np.argmax(total_per_region)
print("\nBest performing region:", best_region_index + 1)
print("Highest sales:", total_per_region[best_region_index])