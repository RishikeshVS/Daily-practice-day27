list1=[1,2,3,4]
list2=[5,6,7,8]
result=[]
for i in range(len(list1)):
    result.append(list1[i]+list2[i])
print("Element wise sum:",result)

# ***************************************************************

import numpy as np
arr1=np.array(list1)        # arr1=np.array([1,2,3,4])
arr2=np.array(list2)
mainresult=arr1+arr2
print("Element wise sum using numpy:",mainresult)
