#shape and dimensions
import numpy as np
a=np.array([1,2,3])#1 dim only one list
print(a.ndim)
print(a.shape)

#arange
b=np.arange(1,10,2)# normally like a for loop
print(b)

#linspace
c=np.linspace(1,6,9)#(evenly dividing numbers between start ,stop,number of values we want)
print(c)

#logspace
d=np.logspace(1,3,4)#(start,end in powers, number of values we need)
print(d)

#zeros
e=np.zeros(5)# number of zeros we want
#if we want in matrix
e1=np.zeros([2,3])# we can have any dimensions
print(e)
print(e1)


#np.ones
f=np.ones(5,dtype=int)
f1=np.ones([3,3], dtype=str)
print(f)
print(f1)

#full
g=np.full(10,2)#if we want the value as per our wish
g1=np.full([2,3],5) #it will print matrix of element 5 
print (g)
print(g1)

#empty
h=np.empty([1,2])#uninitialed array: create an array withou setting any values (faster)
print(h)

#random.rand
i=np.random.rand(10)#random float between 0 to 1
i=np.random.rand(2,4)#no need of writing in [] because it is already considering it
print(i)

#random.randn
j=np.random.randn(10)
j1=np.random.randn(2,3)#random float where mean=0 sd=1
print(j)
print(j1)

#random.randint
k=np.random.randint(10,100)
k1=np.random.randint(10,100,10)#random number if not provided the siz meaning the 3rd element then by default will provide one value
k2=np.random.randint(10,100,[2,3])#6 random number and divided into ro and column
print(k)
print(k1)
print(k2)
