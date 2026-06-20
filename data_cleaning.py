import pandas as pd
import numpy as np

# load superstore dataset
df = pd.read_csv('superstore_data.csv', encoding='latin1')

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

df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df['Shipping_Days'] = (df['Ship Date'] - df['Order Date']).dt.days

category_profit = df.groupby('Category')[['Sales', 'Profit']].sum()
category_profit['Profit_Margin'] = (category_profit['Profit'] / category_profit['Sales'] * 100).round(2)
print(category_profit)

# filter out invalid rows
df = df.dropna(subset=['Sales', 'Profit'])

print("Cleaned shape:", df.shape)
print("\nSummary Statistics:")
print(df[['Sales', 'Profit', 'Quantity']].describe())

# save cleaned data
df.to_csv('superstore_cleaned.csv', index=False)
