import pandas as pd


#HANDLING MISSING VALUES


employees = {
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Yash", "Amit", None, "Rahul", "Sneha"],
    "Age": [22, None, 24, 27, 23],
    "Salary": [45000, 52000, None, 60000, 55000]
}

df = pd.DataFrame(employees)

print(df)

print("deleting null values\n:")

print(df.isnull().sum())#isnull check null values and sum gives total null values in each column
print(df.dropna())#as inplace true is not used it will create dataframe

print("\n")
print(df.dropna(how="any"))#any row that null values

print("\n")
print(df.dropna(how="all"))#drop only if all the values in a row are null

print("\n")
print("filling null values\n:")

print(df["Age"].fillna(df["Age"].mean()))
print(df["Salary"].fillna(df["Salary"].median()))

#two types of fillna forward and backward
#in forward fill the previous values replace null value
#in backward fill it is vice versa

print(df["Age"].ffill())
print(df["Age"].bfill())

df["Name"]=df["Name"].replace("Rahul","Bahubali")
print(df)


