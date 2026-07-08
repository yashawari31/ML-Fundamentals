import pandas as pd

s=pd.Series([10,20,30,40,50])

print(s)
print(s.values)
s.name="values"
print(s[0:3])


#iloc->location based indexing
print(s.iloc[2])
print(s.iloc[[0,3,4]])

#iloc can only used with integer based indexes

index=["apple","banana","cherry","dates","fig"]
s.index=index #it will change the index of the series
print(s)

#loc->label based indexing
print(s.loc["apple"])

#in loc we can use the label based indexing and also we can use the boolean indexing
#in loc  your start and end index is inclusive but in iloc your start index is inclusive and end index is exclusive

#converting a dictionary to series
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

print(s2.loc["Guava"])


