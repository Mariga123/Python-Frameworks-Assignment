import csv
import streamlit as st
import pandas as pd

file_path = r"..\metadata.csv"  # Use raw string to avoid escape sequence warnings
# or alternatively:
# file_path = "../metadata.csv"

# Load data
df = pd.read_csv(file_path, low_memory=False)

# Convert date columns to datetime format (replace with your actual date columns)
date_columns = ['date_column1', 'date_column2']
for col in date_columns:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

# Streamlit app layout
st.title("Metadata Explorer")
st.write("This simple Streamlit app lets you explore your metadata CSV file interactively.")

# Show a sample of the data
st.subheader("Sample Data")
st.dataframe(df.head())

# Interactive widgets
st.sidebar.header("Filter Options")

# Dropdown for selecting a column to visualize (choose a numeric column if possible)
numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
if numeric_columns:
    selected_column = st.sidebar.selectbox("Select a numeric column to visualize", numeric_columns)
    st.subheader(f"Histogram of {selected_column}")
    bins = st.sidebar.slider("Number of bins", min_value=5, max_value=50, value=20)
    st.bar_chart(df[selected_column].value_counts(bins=bins, sort=False))
else:
    st.info("No numeric columns available for visualization.")

# Dropdown for filtering by a categorical column
categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()
if categorical_columns:
    selected_cat_col = st.sidebar.selectbox("Filter by category", categorical_columns)
    unique_values = df[selected_cat_col].dropna().unique()
    selected_value = st.sidebar.selectbox(f"Select value in {selected_cat_col}", unique_values)
    filtered_df = df[df[selected_cat_col] == selected_value]
    st.subheader(f"Data filtered by {selected_cat_col} = {selected_value}")
    st.dataframe(filtered_df.head())
else:
    st.info("No categorical columns available for filtering.")