import numpy as np

arr1=np.array(["1",2,3,4,5])
print(arr1)
print(type(arr1))

list=["python",1,2,3.5,1.000011]
arr2=np.array(list)
print(arr2)
#typecasting in numpy 
arr3=np.array([1,2,2,4],dtype=float)
print(type(arr3))

arr4=np.array([1,2,3,4,5])
print(arr4)
arr5=arr4.astype(np.float64)
print(arr5)
arr6=arr4.astype(np.str_)
print(arr6)

arr7=np.array([[[1,2,3,5],[1,2,3,5]],[[1,2,3,4],[1,2,3,4]]])
print(arr7.ndim)    #dimension
print(arr7.size)    #size of array
print(arr7.itemsize)    #size of array in bytes
print(arr7.shape)   #shape of array
print(arr7)