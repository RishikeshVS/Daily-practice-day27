import numpy as np

a=np.array([10,20,30,40,50,60])

print(a[0])         # 10
print(a[1:3])       # [20 30]
print(a[-1])        # 60 (last element)
print(a[:3])        # [10 20 30] (from start to index 2)
print(a[2:])        # [30 40 50 60] (from index 2 to end)
print(a[::2])       # [10 30 50] (every second element)
print(a[::-1])      # [60 50 40 30 20 10] (reversed array)

# array[start : stop : step]


b=np.array([[1,2,3],
            [4,5,6],
            [7,8,9]])

print(b[0,2])           # 3 (1st row, 3rd column)
print(b[1][1])          # 5 (2nd row, 2nd column)
print(b[-1,-1])         # 9 (last row, last column)

print(a[[1,3,4]])       # [20 40 50] (specific indices)
print(b[[0,2],[1,2]])   # [2 9] -> (0,1) and (2,2)

print(a[a>30])          # [40 50 60] (elements greater than 30)
print(b[b%2 == 0])      # [2 4 6 8] (even numbers in 2D array)




