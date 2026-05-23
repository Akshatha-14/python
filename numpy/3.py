import numpy as np
arr=np.array([1,2,3,4,5])
print(arr.dtype)
#Numpy Data Types and type casting

lst=["string",1,3,4,5]
a=np.array(lst)
print(a)

b=np.array(arr,dtype=np.complex64)
print(b)

#typecasting is usually done by astype
new_arr=arr.astype(np.float64)
print(new_arr)

#typecasting error
#n=np.array(["1","2","hello"])
#new_arr2=n.astype(np.int64)#cannot covert hello to int
#print(new_arr2)

#how to create a multi dimensional array manually
k=np.array([[1,2,3],[4,5,6]])#this is how we create array of 2d with extra square bracket
print(k.ndim,"dimension",k.size,"no of element",k.shape,"shape",k.itemsize,"bytes")#itemsize means each element occuppy how many bytes


