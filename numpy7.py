import numpy as np
#splitting 
arr1=np.array([[1,2],[3,4],[4,5],[4,5]])
print(np.split(arr1,1))

arr2=np.array([[[1,2],[3,4]],[[4,5],[5,6]]])
print(arr2)
print(np.vsplit(arr2,2))

#repeating 
# repeat each element in array
arr3=np.array([[1,2],[3,4]])
print(np.repeat(arr3,2))
#tile -> repeat full array
print(np.tile(arr3,2))

#aggregation functions 
arr=np.array([1,2,3,4,5,6])
print(np.sum(arr))
print(np.mean(arr))
print(np.median(arr))
print(np.std(arr)) #np.standard devietion 
print(np.min(arr)) #minimum value
print(np.max(arr)) #maximum value
print(np.var(arr)) #varience 

arr=np.array([[1,2],[3,4]])
print(np.sum(arr,axis=1))
print(np.sum(arr,axis=0))

#commulative operaton
arr=np.array([1,2,3,4])
print(np.cumsum(arr))
print(np.cumprod(arr)) 

#Condtional basics chioce 

arr=np.array([1,2,3,4,5,6,7])
i=(1,3,5)
print(np.take(arr,i))
print(np.nonzero(arr))

print(np.where(arr>4))
mask=np.where(arr>3,True,False)

print(arr[mask])

mask=np.argwhere(arr>2)
print(mask)
print(arr[mask])

print(np.logical_or(arr>2,arr>6))
print(np.logical_and(arr>2,arr>3))















































































