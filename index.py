import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

print("Add 10:", a + 10)
print("Multiply by 2:", a * 2)

print("Sum:", np.sum(a))
print("Mean:", np.mean(a))
print("Max:", np.max(a))
print("Min:", np.min(a))

print("Square:", np.power(a, 2))
print("Square Root:", np.sqrt(a))

arr = np.array([9, 3, 7, 1, 5])
print("Sorted array:", np.sort(arr))

print("First element:", a[0])
print("Slice (1 to 3):", a[1:3])