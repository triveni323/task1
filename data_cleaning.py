import pandas as pd

df = pd.read_csv('../data/raw_dataset.csv')
df = df.drop_duplicates()
df = df.fillna(method='ffill')
df.columns = df.columns.str.lower().str.replace(' ', '_')

if 'date_of_birth' in df.columns:
    df['date_of_birth'] = pd.to_datetime(df['date_of_birth'], errors='coerce')
    df['age'] = 2025 - df['date_of_birth'].dt.year

df.to_csv('../data/cleaned_dataset.csv', index=False)
print("Data cleaning completed!")
