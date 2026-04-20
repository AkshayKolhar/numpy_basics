import numpy as np

#Transpos of the matrix
arr1=np.array([[1,2,3],[3,4,5]])
print(arr1)
print(arr1.shape)
print(arr1.transpose())

#swapaxes -> swaping the two specific axis in a matrix

arr2=np.array([[[1,2],[3,4]],[[2,3],[4,5]],[[9,8],[7,6]]])
print(arr2.shape)
print(arr2)
swap=np.swapaxes(arr2,0,2)
print(swap)

#Concatening 
arr1=np.array([1,2])
arr2=np.array([3,4])
print(np.concatenate((arr1,arr2)))

arr3=np.array([[[1,2],[3,4]],[[5,6],[6,5]]])
arr4=np.array([[[5,6],[7,8]],[[4,3],[4,3]]])
print(np.concatenate((arr3,arr4)))

#V-stack -> vertical stack

print(np.vstack((arr3,arr4)))
#H-stack -> horizontal stack
print(np.hstack((arr3,arr4)))

print(np.stack((arr3,arr4),axis=0))