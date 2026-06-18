import pandas as pd
data = {
 "Name": ["John", "Anna", "Peter"],
 "Age": [28, 32, 25],
 "Salary": [50000, 62000, 48000]
}
df = pd.DataFrame(data)
print("First Two Rows:")
print(df.head(2))
df["Department"] = ["HR", "IT", "Finance"]
print("\nAfter Adding Department:")
print(df)
df = df.drop("Age", axis=1)
print("\nAfter Removing Age Column:")
print(df)