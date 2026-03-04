import numpy as np
names = np.array(["Aman", "Riya", "Karan", "Sneha", "Rahul"])
marks = np.array([78, 92, 85, 88, 76])
print("Student Names:", names)
print("Student Marks:", marks)
sorted_indices = np.argsort(marks)[::-1]
sorted_names = names[sorted_indices]
sorted_marks = marks[sorted_indices]
print("\nStudent Ranking:")
for rank, (name, mark) in enumerate(zip(sorted_names, sorted_marks), start=1):
    print(f"Rank {rank}: {name} → {mark}")
print("\nTopper:", sorted_names[0])
print("Highest Marks:", sorted_marks[0])
