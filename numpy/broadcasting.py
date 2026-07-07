import numpy as np


#broadcasting means that numpy will automatically expand the smaller array to match the shape of the larger array so that they can be combined in an operation. This is a powerful feature that allows for efficient computation without the need for explicit loops.
a=np.array([[1,2,3],[4,5,6]])
b=np.array([[10],[20]])
print(a+b)#broadcasting will expand b to match the shape of a and then add the two arrays element-wise