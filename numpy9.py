import numpy as np

a=np.array([[1,2,3],
            [4,5,6],
            [7,8,9]])

print("\n Original Array:")
print(a)

#Sum by columns(axis=0)
column_sum=np.sum(a,axis=0)
print("\n Sum by columns:")
print(column_sum)

#Sum by rows(axis=1)
row_sum=np.sum(a,axis=1)
print("\n Sum by rows:")
print(row_sum)
