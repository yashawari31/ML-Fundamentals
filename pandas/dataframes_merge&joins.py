import pandas as pd

emp1 = {
    "Emp_ID": [101, 102, 103],
    "Name": ["Yash", "Amit", "Priya"],
    "Age": [22, 25, 24],
    "Salary": [45000, 52000, 48000]
}

emp2 = {
    "Emp_ID": [104, 105, 106],
    "Name": ["Rahul", "Sneha", "Rohan"],
    "Age": [27, 23, 26],
    "Salary": [60000, 55000, 50000]
}

df1 = pd.DataFrame(emp1)
df2 = pd.DataFrame(emp2)

print("DataFrame 1")
print(df1)

print("\nDataFrame 2")
print(df2)

result = pd.concat([df1, df2])
print(result)