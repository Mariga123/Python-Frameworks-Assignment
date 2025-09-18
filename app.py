import csv
import pandas as pd
file_path = "..\metadata.csv" # Update this path to your CSV file location

# Reading our CSV file named 'metadata.csv' and is in the same directory as your script
df = pd.read_csv(file_path, low_memory=False)

# This line reads the data from metadata.csv into a pandas DataFrame called df, this will display the first five rows of the DataFrame
print(df.head())

# Print data types of each column
print(df.dtypes)

# Check for missing values in important columns
important_columns = ['column1', 'column2']  # Replace with your actual column names
print(df[important_columns].isnull().sum())

# Convert date columns to datetime format
date_columns = ['date_column1', 'date_column2']  # Replace with your actual date column names
for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors='coerce')