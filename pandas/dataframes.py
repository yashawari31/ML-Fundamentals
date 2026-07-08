import pandas as pd



students = {
    "Roll_No": [101, 102, 103, 104, 105],
    "Name": ["Yash", "Amit", "Sneha", "Priya", "Rahul"],
    "Branch": ["CSE", "IT", "ENTC", "AIDS", "CSE"],
    "Marks": [85, 78, 92, 88, 81]
}

df = pd.DataFrame(students)

print(df)

print(df.head(3))  # Display the first 3 rows of the DataFrame
print(df.tail(2))  # Display the last 2 rows of the DataFrame

print(df.iloc[1:4])  # Display rows from index 1 to 3 (4 is exclusive)
print(df.loc[1:4,["Branch","Marks"]])  # Display rows from index 1 to 4 (inclusive) and only the "Branch" and "Marks" columns

print(df["Branch"])  # Display the "Branch" column
print(df[["Name", "Marks"]])  # Display the "Name" and "Marks" columns

df.drop("Roll_No",axis=1, inplace=True)  # Drop the "Roll_No" column
print(df)  # Display the DataFrame after dropping the column
#by default inplace is false,so if we drop a column it will delete it from original dataframe
#axis=1 means droping a whole column
#axis=0 means dropping a row
print(df.shape)#(5,3) here 5 rows and 3 columns
print(df.info())#gives information about the dataframe
print(df.describe())#gives statistical information about the dataframe

print("\n")

