import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Age": [23, 45, 19, 34, 52, 28, 41, 21, 37, 60,
            25, 49, 31, 18, 56, 39, 27, 44, 33, 51],

    "Salary": [35000, 72000, 28000, 51000, 89000,
               46000, 61000, 33000, 98000, 55000,
               41000, 76000, 67000, 29000, 85000,
               49000, 57000, 93000, 38000, 64000],

    "Department": [
        "HR", "IT", "Sales", "Finance", "IT",
        "HR", "Marketing", "Sales", "Finance", "IT",
        "Marketing", "HR", "Sales", "Finance", "IT",
        "Marketing", "HR", "Sales", "Finance", "IT"
    ]
}

df=pd.DataFrame(data)
print(df.head(5))

#bivariate->numerical and numerical

#scattered plot
plt.scatter(df["Salary"],df["Age"],color="red")
plt.show()

#barchart
plt.bar(df["Age"],df["Salary"])
plt.show()

#bivariate->numerical and categorical

hr_salary=df[df["Department"]=="HR"]["Salary"]
print(hr_salary)

it_salary=df[df["Department"]=="IT"]["Salary"]
print(it_salary)

sales_salary=df[df["Department"]=="Sales"]["Salary"]
print(sales_salary)

finance_salary=df[df["Department"]=="Finance"]["Salary"]
print(finance_salary)

plt.boxplot([hr_salary,sales_salary,it_salary,finance_salary],tick_labels=["HR","Sales","IT","Finance"])
plt.show()

#piechart
sal_by_dept=df.groupby ("Department")["Salary"].sum()
print(sal_by_dept)
plt.pie(sal_by_dept,labels=sal_by_dept.index,autopct="%1.1f")
plt.show()




