nums=[1,2,3]
result=[]
for x in range(len(nums)):
    res=nums[x]**2
    result.append(res)
print("Squared elements:",result)

# ***************************************************************

import numpy as np
arr=np.array(nums)
print("Squared elements using numpy:",arr**2)