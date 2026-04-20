import numpy as np

angels=np.array([0,np.pi,np.pi/2])
print(np.sin(angels))       #indexing 

arr5=np.array([1,2,3,4,5])
print(arr5[-1:-6:-1])

arr6=np.array([[1,2,3],[2,3,4],[3,5,6]])
print(arr6[0:2,1:3])

ind=[2,6]
print(np.take(arr6,ind))

arr7=np.array([1,2,3,4,5,6,7])
for i in np.nditer(arr7):
    print(i,end=" ")
print("")

for i,x in np.ndenumerate(arr6):
    print(i,":",x,end =" ")
print("")
#view
arr8=np.array([1,2,3,4,5])
view=arr8[1:3]
view[0]=200
print(view)
print(arr8)

#copy
copy=arr8[1:3].copy()
copy[0]=6
print(copy)
print(arr8)
