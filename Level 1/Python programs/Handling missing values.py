import pandas as pd
import numpy as np
data = {
 "A": [10, 20, np.nan, 40],
 "B": [5, np.nan, 15, 20],
 "C": [1, 2, 3, np.nan]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print("\nMissing Values:")
print(df.isnull())
df = df.fillna(df.mean(numeric_only=True))
print("\nAfter Filling Missing Values:")
print(df)
df = df.dropna()
print("\nAfter Dropping Remaining Missing Rows:")
print(df)