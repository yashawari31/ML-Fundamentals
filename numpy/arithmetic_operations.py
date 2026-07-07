import numpy as np

a=np.array([1,2,3,4,5])
b=np.array([6,7,8,9,10])

print(a+b)#adds the two arrays element-wise
print(a-b)#subtracts the two arrays element-wise        
print(a*b)#multiplies the two arrays element-wise
print(a/b)#divides the two arrays element-wise
print(b%a)#modulus of the two arrays element-wise
print(a**2)#raises each element of the array to the power of 2
print(a**b)#raises each element of the first array to the power of the corresponding element of the second array

arr=np.array([[1,2,3],[4,5,6]])
#universal functions (ufuncs) are functions that operate element-wise on arrays
print(np.sqrt(arr))#calculates the square root of each element of the array 
print(np.exp(arr))#calculates the exponential of each element of the array
