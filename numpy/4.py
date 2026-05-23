#array reshaping=Reshape,Ravel,flatten
import numpy as np
arr=np.array([1,2,3,4,5,6])
reshaped=arr.reshape(2,3)
reshaped[0][0]=200
print(reshaped)

#Ravel is to covert array into 1 d and flatten changes the array to 1 d and the chages are not implied in 1 st array
reshaped2=reshaped.ravel()
reshaped2[0]=100
print(reshaped2)

reshaped3=reshaped.flatten()
reshaped3[0]=300
print(reshaped3)
print(reshaped)

#Arithmetic operations on Array
a=np.array([1,2,3])
b=np.array([4,5,6])
#Addition
print(a+b)
#Subtraction
print(a-b)
#Multiplication
print(a*b)
#Division
print(a/b)


#universal functions
n=np.array([3,4,509,8])
print(np.sqrt(n))
print(np.exp(n))#exponential e^x
print(np.log(n))

#sine function
angles=np.array([0,np.pi/2,np.pi])
print(np.sin(angles))

#indexing and slicing
arr=np.array([1,2,3,4,5,6])
print(arr[-1:-4:-1])#we have to give the step as -1 to get the reverse order else shows empty []
print(arr[::2])#to get the alternate elements

#multidimensional array indexing and slicing
arr2d=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr2d[0][1])#to get the element at 0 th row and 1 st column
print(arr2d[0:2,0:1])#to get 2 rows and 1 column


#index array-> Advanced indexing
#np.take is a built in function to perform indexing and slicing
arr=np.array([1,2,3,4,5,6])
ind=[0,2,]
print(np.take(arr,ind))
print(np.take(arr2d,ind,axis=1))#to get the 0 th and 2 nd column of arr2d
print(np.take(arr2d,ind,axis=0))#to get the 0 th and 2 nd row of arr2d

#iterating with nditer
for x in np.nditer(arr2d):
    print(x,end=" ")#to print in the same line

#iterating with ndenumerate
for ind,arr2d in np.ndenumerate(arr2d):
    print(f"Index: {ind}, Value: {arr2d}")


#Views and Copies
arr=np.array([1,2,3,4,5,6])
view=arr[1:3]
view[0]=100
print(view)

copy=arr[1:3].copy()
copy[0]=200
print(copy)
print(arr)

#transpose of an array
arr2d=np.array([[[1,2,3],[4,5,6],[7,8,9]]])
s=arr2d.transpose()
print(s)

#swapaxes is to swap the axes of an array
k=arr2d.swapaxes(0,1)
print(arr2d.shape)
print(k.shape)

#conactination
a=np.array([1,2,3])
b=np.array([4,5,6])
print(np.concatenate((a,b)))#to concatenate 1 d arrays

#vstack is to stack arrays vertically,hstack is to stack arrays horizontally
print(np.vstack((a,b)))#to stack 1 d arrays vertically
print(np.hstack((a,b)))#to stack 1 d arrays horizontally


#splitting the arrays
arr1=np.array([[1,2,3],[4,5,6],[2,3,4],[3,4,5]])
print(np.split(arr1,2))
#print(np.split(arr1,3))#cannot split cause not evn
#hsplit is to split the array horizontally,vsplit is to split the array vertically
print(np.hsplit(arr1,3))#to split the array horizontally into 3 parts
print(np.vsplit(arr1,2))



#repeating
arr=np.array([1,2,3,4])
print(np.repeat(arr,2))#to repeat each element 2 times

#tile
print(np.tile(arr,2))

#Aggregate Function
print(np.sum(arr))
print(np.mean(arr))
print(np.median(arr))
print(np.std(arr))
print(np.var(arr))
print(np.min(arr))
print(np.max(arr))
print(np.sum(arr1,axis=1))


#Cumulative operations-> running total
print(np.cumsum(arr))
print(np.cumprod(arr))

#conditional based choices
result=np.where(arr<2,"high","low")
print(result)
arr=np.array([[1,2,3],[2,3,4],[4,5,6]])
print(np.argwhere(arr>2))#to get the index of the element which is greater than 2

#logical_and logical_or logical_not
print(np.logical_and(arr>2,arr<5))#to get the elements which are greater than 2 and less than 5
print(np.logical_or(arr<2,arr>5))#to get the elements which are less than 2 or greater than 5
print(np.logical_not(arr>2))#to get the elements which are not greater than 2

#nonzero
arr=np.array([0,0,6,9])
print(np.nonzero(arr))
