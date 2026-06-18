import pandas as pd
df = pd.DataFrame({
 "Date": ["2025-01-15", "2025-03-20", "2025-06-10"]
})
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
print(df)
date1 = pd.to_datetime("2025-01-01")
date2 = pd.to_datetime("2025-06-01")
difference = date2 - date1
print("\nDifference Between Dates:")
print(difference)