import numpy as np

print(np.random.rand(3))                    # 3 random numbers between 0 and 1
print(np.random.rand(2,3))                  # Output: Random values between 0 and 1 2x3 array like:

print(np.random.randint(1,10,4))            # 4 random integers from 1 to 9
print(np.random.randint(10,20,size=(2,3)))  # Output: Random integers from 10 to 19 in a 2x3 shape
print(np.random.randint(1,10,(2,3)))        # 2x3 array of random integers between 1 and 9

print(np.random.choice([10,20,30],size=5))  # Pick 5 values randomly from given list



# np.random.rand(d1, d2, ...)        # Random floats in [0.0, 1.0), shape = (d1, d2, ...)
# np.random.randint(low, high, size) # Random integers from low (inclusive) to high (exclusive), size = shape
# np.random.choice(array, size)      # Randomly picks values from given array