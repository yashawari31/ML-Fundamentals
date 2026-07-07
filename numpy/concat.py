import numpy as np
a = np.array([1, 2, 3])
b=np.array([4, 5, 6])
#concatenating two 1D arrays
c=np.concatenate((a,b))
print(c)

#vertically stacking two 1D arrays(vstack)
d=np.vstack((a,b))
print(d)

#horizontally stacking two 1D arrays(hstack)
e=np.hstack((a,b))
print(e)

#repeat and tile functions
f=np.repeat(a, 2)
g=np.tile(a, 2)
print(f)
print(g)

#aggregate functions
arr=np.array([[1,2,3],[4,5,6]])
print(arr)
print(np.sum(arr))#sum of all elements
print(np.sum(arr, axis=0))#sum of each column
print(np.sum(arr, axis=1))#sum of each row
print(np.mean(arr))#mean of all elements
print(np.median(arr))#median of all elements
print(np.cumsum(arr))#cumulative sum of all elements


#conditional selection
arr1=np.array([1,2,3,4,5])
print(arr1)
print(arr1[arr1 > 3])#select elements greater than 3

arr2=np.array([[20,30,200],[300,45,77]])
print("argwhere used:\n")
print(np.argwhere(arr2>50))#returns the indices of elements greater than 50