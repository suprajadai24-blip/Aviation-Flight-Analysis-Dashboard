
import pandas as pd
import numpy as np

# Load the aviation dataset
df = pd.read_csv("dataset/aviation_flight_dataset_1000.csv")

# Display project heading
print("=" * 60)
print("AVIATION & TRAVEL ANALYTICS")
print("Flight Delays, Cancellation Patterns & Airline Reliability")
print("=" * 60)

# Display dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

# Display first five records
print("\n2. FIRST FIVE RECORDS")
print(df.head())

# Display column information
print("\n3. DATASET INFORMATION")
df.info()

# Display statistical summary
print("\n4. STATISTICAL SUMMARY")
print(df.describe())

# Display missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# Display duplicate records
print("\n6. DUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nDataset inspection completed successfully!")
