import numpy as np
sizes = np.array([50, 49, 52, 47, 51, 53, 48, 50, 46, 52])
print("Product Sizes:", sizes)
min_size = 48
max_size = 52
good_products = sizes[(sizes >= min_size) & (sizes <= max_size)]
defective_products = sizes[(sizes < min_size) | (sizes > max_size)]
print("\nGood products:", good_products)
print("Defective products:", defective_products)
print("\nTotal products:", sizes.size)
print("Number of good products:", good_products.size)
print("Number of defective products:", defective_products.size)
avg_size = np.mean(sizes)
print("\nAverage product size:", avg_size)
defective_indices = np.where((sizes < min_size) | (sizes > max_size))
print("\nDefective product indices:", defective_indices[0])
