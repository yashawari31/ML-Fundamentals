import matplotlib.pyplot as plt
import pandas as pd
data = {
    "Salary": [35000, 72000, 28000, 51000, 89000,
               46000, 61000, 33000, 98000, 55000,
               41000, 76000, 67000, 29000, 85000,
               49000, 57000, 93000, 38000, 64000],

    "Department": ["HR", "IT", "Sales", "Finance", "IT",
                   "HR", "Marketing", "Sales", "Finance", "IT",
                   "Marketing", "HR", "Sales", "Finance", "IT",
                   "Marketing", "HR", "Sales", "Finance", "IT"]
}
df=pd.DataFrame(data)
count=df["Department"].value_counts()
print(count)

#piechart
plt.pie(count,labels=count.index,autopct="%1.1f",explode=[0.1,0.2,0,0,0.1])
plt.show()

#countplot
plt.bar(count.index,count)
plt.show()