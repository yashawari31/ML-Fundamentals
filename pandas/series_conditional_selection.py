import pandas as pd
fruits = {
    "Guava": 2.6,
    "Avocado": 2.0,
    "Jackfruit": 1.7,
    "Kiwi": 1.1,
    "Orange": 0.9,
    "Banana": 1.1,
    "Apple": 0.3,
    "Mango": 0.8
}

print(fruits)
s2=pd.Series(fruits,name="Protein")
print(s2)

#conditional selection in series
print(s2[s2>1.0]) #it will return the values which are greater than 1.0

#logical operators:and ,or and not
print(s2[(s2>1.0) & (s2<2.0)]) #it will return the values which are greater than 1.0 and less than 2.0
print(s2[(s2>1.0) | (s2<1.0)]) #it will return the values which are greater than 1.0 or less than 1.0

