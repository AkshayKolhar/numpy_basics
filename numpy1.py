import os



import numpy as np
arr=np.arange(1,11)   #creating a arrays using numpy
print(arr)

arr1=np.linspace(1,2,5)    #linspace: dividing evenly or evenly spacing 
print(arr1)

arr2=np.logspace(1,3,3)    # it is an logorithms scale array and 
print(arr2)                 #np.logspace(starting,ending->powers,no.of values)

arr3=np.zeros([3,3,4],dtype=int)
print(arr3)             #gives a list of zeros u required\ np.zeros(no of zeros u want) 

arr4=np.ones(5,dtype=int)
print(arr4)                 #gives a array of full of ones in it \ np.ones(no of ones u want) 

arr5=np.full([2,3],3)
print(arr5)             #create an array full of any value 

arr6=np.empty([2,3])    #create a empty array
print(arr6)

arr7=np.random.rand(2,3,6)  #creat a array which have num between 0->1 in givnen dim
print(arr7)

arr8=np.random.randn(2,3) #similer to upside one , but it choses some neg-ve values also 
print(arr8)

arr9=np.random.randint(10,100,2)  #gives random values 
print(arr9)
push_to_github()
