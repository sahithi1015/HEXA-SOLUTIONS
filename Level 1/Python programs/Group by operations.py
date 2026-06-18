import pandas as pd
data = {
 "Department": ["HR", "IT", "Finance", "HR", "IT"],
 "Employee": ["John", "Anna", "Peter", "Mike", "Linda"],
 "Salary": [50000, 62000, 48000, 52000, 58000]
}
df = pd.DataFrame(data)
grouped = df.groupby("Department")["Salary"].mean()
print("Average Salary by Department:")
 print(grouped)