import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Age": [23, 45, 19, 34, 52, 28, 41, 21, 37, 60,
            25, 49, 31, 18, 56, 39, 27, 44, 33, 51],

    "Salary": [35000, 72000, 28000, 51000, 89000,
               46000, 61000, 33000, 98000, 55000,
               41000, 76000, 67000, 29000, 85000,
               49000, 57000, 93000, 38000, 64000],

    "Experience": [1, 20, 0, 8, 28,
                   4, 15, 2, 12, 35,
                   3, 24, 9, 0, 31,
                   14, 5, 19, 7, 26],

    "Department": [
        "HR", "IT", "Sales", "Finance", "IT",
        "HR", "Marketing", "Sales", "Finance", "IT",
        "Marketing", "HR", "Sales", "Finance", "IT",
        "Marketing", "HR", "Sales", "Finance", "IT"
    ]
}

df = pd.DataFrame(data)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d")

ax.scatter(
    df["Age"],
    df["Experience"],
    df["Salary"],
    s=60
)

ax.set_title("3D Scatter Plot")
ax.set_xlabel("Age")
ax.set_ylabel("Experience")
ax.set_zlabel("Salary")

plt.show()