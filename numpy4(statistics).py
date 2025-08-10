import numpy as np

arr=np.array([10,20,30])

print(arr.mean())   # 20.0
print(arr.sum())    # 60
print(arr.max())    # 30
print(arr.min())    # 10


print(arr.std())       # Standard deviation
print(arr.var())       # Variance
print(arr.prod())      # Product (10 * 20 * 30 = 6000)
print(arr.cumsum())    # Cumulative sum -> [10 30 60]
print(arr.cumprod())   # Cumulative product -> [10 200 6000]
print(arr.argmin())    # Index of min value -> 0
print(arr.argmax())    # Index of max value -> 2


print(np.ptp(arr))      # Max - Min -> 20
