import numpy as np

arr=np.array([1,2,3,4,5])#creates a 1D array
print(arr)

list=["yash",47,0]
arr1=np.array(list)#creates a 1D array from a list
print(arr1)

#numpy data types
#int32-1,2,3
#int64-100,2500(default int type)
#float32-1.0,2.0,3.0
#float64-1.0,2.0,3.0(default float type)
#bool-True,False
#complex-1+2j,3+4j

arr3=np.array([1,3,5,22])
print(arr3.dtype)#returns the data type of the array elements
arr4=np.array([1,45,67],dtype=np.float64)#specifies the data type of the array elements
print(arr4.dtype)#returns the data type of the array elements
print(arr4)

arr5=np.array([1,2.3,3.7,4.5],dtype=np.int64)#specifies the data type of the array elements
print(arr5)

#Typecasting
new_arr=arr5.astype(np.float64)#converts the data type of the array elements to float64
print(new_arr)


#multi-dimensional arrays
arr6=np.array([[1,2,3],[4,5,6]])#creates a 2D array
print(arr6)

#reshaping arrays
arr7=np.array([[1,2,3],[4,5,6],[7,8,9]])
reshaped_arr=arr7.reshape(1,9)#reshapes the array to 1 row and 9 columns
print(reshaped_arr)

#raveling arrays
raveled_arr=arr7.ravel()#flattens the array to 1D
print(raveled_arr)

#flattening arrays
flattened_arr=arr7.flatten()#flattens the array to 1D
print(flattened_arr)

#difference between ravel and flatten
#ravel returns a view of the original array, while flatten returns a copy of the original

