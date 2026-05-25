#broadcasting
import numpy as np

image=np.array([[200,150],[100,250]])
print(image)
print(image.shape)
brightness=image+ np.array([50,])
print(brightness)


#vectorzation no.vectorize()-> convert a regular fuction to be applied on an  array
def square(x):
    return x*x
a=np.vectorize(square)

print(a(image))

#np.nan is used to represent missing values in an array
arr=np.array([1,2,np.nan,4])
print(arr)

#np.isnan() is used to check for nan values in an array
print(np.isnan(arr))

#np.inf is used to represent infinity in an array -np.inf is used to represent negative infinity
inf_arr=np.array([1,2,np.inf,4])
print(inf_arr)

#np.isfinite() is used to check for finite values in an array np.isinf() is used to check for infinity values in an array
print(np.isfinite(inf_arr))
print(np.isinf(inf_arr))

#np.nan_to_num() is used to replace nan values with a specified value and inf values with a specified value
print(np.nan_to_num(arr,nan=0))
print(np.nan_to_num(inf_arr,inf=0))