import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load Dataset

df = pd.read_csv("cleaned_cloud_cost.csv")
print(df)

# Step 3: Display First 5 Records

print("First Five Records:")
print(df.head())

# Step 4: Display Dataset Information

print("\nDataset Information:")
print(df.info())

# Step 5: Display Dataset Shape

print("\nDataset Shape:")
print(df.shape)

# Step 6: Display Column Names

print("\nColumn Names:")
print(df.columns)