import pandas as pd

employees = {
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Yash", "Amit", "Priya", "Rahul", "Sneha"],
    "Age": [22, 25, 24, 27, 23],
    "Salary": [45000, 52000, 48000, 60000, 55000]
}

df = pd.DataFrame(employees)

print(df)
print("\n")

df["Salary"]=df["Salary"]+5000  # Increase the salary of all employees by 5000
print(df)  # Display the DataFrame after updating the salary

print("\n")

df.rename(columns={"Emp_ID": "Employee_ID", "Name": "Employee_Name"}, inplace=True)  # Rename columns
print(df)  # Display the DataFrame after renaming columns
#inplace =true means changes to original dataframe
#inplace false means changes in new made dataframe

print(df["Age"].unique())
