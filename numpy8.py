import numpy as np

#Broadcasting 

arr=np.array([1,2,3,4])
print(arr*50)

arr=np.array([[[1,2],[3,4]],[[2,3],[4,5]]])
arr2=arr+100
print(arr2)

#vectorization 
def square(x):
    return x*x

vfuc=np.vectorize(square)
arr=np.array([1,2,3,4,5])
print(vfuc(arr))


#misiing values

arr=np.array([1,np.nan,np.inf,3])
print(arr)

print(np.isnan(arr))
print(np.isinf(arr))

print(np.isfinite(arr))
#replacing

new_arr=np.nan_to_num(arr)
print(new_arr)