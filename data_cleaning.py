import pandas as pd
import numpy as np

# load superstore dataset
df = pd.read_csv('superstore_data.csv')

# data cleaning steps
print("Original shape:", df.shape)
print("Missing values:\n", df.isnull().sum())

# convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# remove duplicates
df = df.drop_duplicates()

# validate numeric columns
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')

# filter out invalid rows
df = df.dropna(subset=['Sales', 'Profit'])

print("Cleaned shape:", df.shape)
print("\nSummary Statistics:")
print(df[['Sales', 'Profit', 'Quantity']].describe())

# save cleaned data
df.to_csv('superstore_cleaned.csv', index=False)
