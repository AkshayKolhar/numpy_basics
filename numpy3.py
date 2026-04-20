import numpy as np

#reshaping the arrays 
arr=np.array([1,2,3,4,5,6,7,8])
arr2=arr.reshape(2,4)
print(arr2)

#ravel Function
arr3=arr2.ravel()
arr3[0]=100
print(arr3)
print(arr2)
print(arr3.ndim)

#flattend function

arr4=arr2.flatten()
arr4[0]=100
print(arr4)
print(arr4.ndim)
print(arr2)

