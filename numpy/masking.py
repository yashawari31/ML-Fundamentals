import numpy as np
arr=np.array([200,49,45,12,909])

mask=np.logical_and(arr>40,arr<900)
print(mask)
print(arr[mask])

mask1=np.logical_or(arr>40,arr<900)
print(mask1)    
print(arr[mask1])

