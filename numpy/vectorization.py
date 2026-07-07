import numpy as np
#np.vecttorize -> converts a regular function to be applied on an array

def square(x):
    return x**2

vfunc=np.vectorize(square)
arr=np.array([1,2,3,4,5])
print(vfunc(arr))#applies the square function to each element of the array