import numpy as np

arr=np.linspace(1,10,5)#start,stop,no. of values(gives 5 values from start to stop that are evenly spaced)
print(arr)

arr1=np.arange(1,10,3)#start,stop,step(gives values from start to stop with step size)
print(arr1)

arr2=np.logspace(1,4,5)#start,stop,no. of values(gives 5 values from start to stop that are evenly spaced on a log scale)
print(arr2)

arr3=np.zeros((2,3))#creates an array of zeros with shape 2x3
print(arr3)

arr4=np.ones((3,2))#creates an array of ones with shape 3x2
print(arr4)

arr5=np.eye(3)#creates an identity matrix of size 3x3
print(arr5)

arr6=np.full((2,2),7)#creates an array of shape 2x2 filled with the value 7
print(arr6)

arr7=np.random.rand(2,3)#creates an array of shape 2x3 with random values between 0 and 1
print(arr7)

arr8=np.random.randn(2,3)#creates an array of shape 2x3 with random values from a standard normal distribution
print(arr8)

arr9=np.random.randint(50,100,(2,3))#creates an array of shape 2x3 with random integers between 10(start) and 100(stop)
print(arr9)