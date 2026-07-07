import numpy as np

#dealing with missing values
# np.nan ->not a number

a=np.array([1,2,np.nan,4,5,np.inf])
print(a)

#np.isnan
#np.isinf
#isfinite
#these are functions used to detect any null values,infinite vallues or finite values
print(np.isnan(a))#detects any null values in the array
print(np.isinf(a))#detects any infinite values in the array
print(np.isfinite(a))#detects any finite values in the array
print("checking values with logical or:\n")
print(np.logical_or((np.isinf(a)),np.isnan(a)))#detects any null or infinite values in the array

new_a=np.nan_to_num(a)#replaces any null or infinite values with 0
print(new_a)