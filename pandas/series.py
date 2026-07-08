import pandas as pd

s=pd.Series([10,20,30,40,50])

print(s)
print(s.values)
s.name="values"
print(s)

#series is a one dimensional data structure in pandas in which only one column exists