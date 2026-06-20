# Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset

import os

csv_path = "data/unemployment.csv"
if not os.path.exists(csv_path):
    defaults = [
        "data/Unemployment_Rate_upto_11_2020.csv",
        "data/Unemployment_in_India.csv"
    ]
    found = [f for f in defaults if os.path.exists(f)]
    if found:
        print("Available datasets:")
        for idx, f in enumerate(found, 1):
            print(f"[{idx}] {f}")
        try:
            choice = input(f"Select a dataset (1-{len(found)}) [default: 1]: ").strip()
            if choice == "" or not choice.isdigit() or int(choice) < 1 or int(choice) > len(found):
                csv_path = found[0]
            else:
                csv_path = found[int(choice) - 1]
        except Exception:
            csv_path = found[0]
    else:
        raise FileNotFoundError("Could not find any unemployment CSV files in the data directory.")

print(f"\nLoading dataset from: {csv_path}")
df = pd.read_csv(csv_path)

# Clean column names by stripping leading/trailing spaces
df.columns = df.columns.str.strip()

# Display Dataset

print("First 5 Records")
print(df.head())

# Dataset Information

print("\nDataset Shape")
print(df.shape)

print("\nColumn Names")
print(df.columns)

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistical Summary")
print(df.describe())

# Remove Missing Values

df = df.dropna()

# Unemployment Rate Distribution

plt.figure(figsize=(8,5))
sns.histplot(df["Estimated Unemployment Rate (%)"], kde=True)
plt.title("Unemployment Rate Distribution")
plt.show()

# State-wise Unemployment Rate

plt.figure(figsize=(12,6))
sns.barplot(
    x="Region",
    y="Estimated Unemployment Rate (%)",
    data=df
)
plt.title("State-wise Unemployment Rate")
plt.xticks(rotation=90)
plt.show()

# Labour Participation Rate Distribution

plt.figure(figsize=(8,5))
sns.histplot(df["Estimated Labour Participation Rate (%)"], kde=True)
plt.title("Labour Participation Rate Distribution")
plt.show()

# Correlation Matrix

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Matrix")
plt.show()