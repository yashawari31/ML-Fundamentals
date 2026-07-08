import pandas as pd


#HANDLING DUPLICATE VALUES

employees = {
    "Emp_ID": [101, 102, 103, 102, 105, 103],
    "Name": ["Yash", "Amit", "Priya", "Amit", "Sneha", "Priya"],
    "Age": [22, 25, 24, 25, 23, 24],
    "Salary": [45000, 52000, 48000, 52000, 55000, 48000]
}

df = pd.DataFrame(employees)

print(df)

df=df.drop_duplicates()
print(df)

#apply and lambda
def multiplying_age(x):
    return x*2

df["Age"]=df["Age"].apply(multiplying_age)
print(df)

df["Age"]=df["Age"].apply(lambda x:x/2)
print(df)