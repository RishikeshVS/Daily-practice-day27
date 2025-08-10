import numpy as np

print(np.empty((2,3)))          # Empty array of shape 2x3
print(np.identity(4))           # 4x4 Identity matrix
print(np.diag([1,2,3]))         # Diagonal matrix with 1, 2, 3 on the diagonal
print(np.repeat([1,2,3],2))     # Repeat each element twice: [1, 1, 2, 2, 3, 3]
print(np.tile([1,2],3))         # Repeat the array [1,2] three times: [1, 2, 1, 2, 1, 2]
print(np.array([1,2,3]))        # Convert list to array
print(np.asarray([1,2,3]))      # Convert list to array (similar to np.array)
print(np.copy(np.array([1,2]))) # Create a copy of an array

a=np.array([[1,2],[3,4]])       # 2D array for further operations
print(np.reshape(a,(4,)))       # Reshape 2D array to 1D
print(np.zeros_like(a))         # Create an array of zeros with the same shape as a
print(np.reshape(a,(2,2)))      # Reshape back to original shape
print(np.ravel(a))              # [1 2 3 4]
print(a.flatten())              # [1 2 3 4]
print(np.transpose(a))          # [[1 3] [2 4]]
