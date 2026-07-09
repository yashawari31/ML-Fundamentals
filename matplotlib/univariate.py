import matplotlib.pyplot as plt
import pandas as pd
data = {
    "Age": [23, 45, 19, 34, 52, 28, 41, 21, 37, 60,
            25, 49, 31, 18, 56, 39, 27, 44, 33, 51]
}

df=pd.DataFrame(data)

print(df.head(5))

#line plot
plt.plot(df["Age"],color="yellow",marker="x",linestyle="-",linewidth="5")

plt.show()

#histogram-tells frequency of data distribution
plt.hist(df["Age"],bins=6,color="red")
plt.show()

#boxplot
plt.boxplot(df["Age"])
plt.show()
