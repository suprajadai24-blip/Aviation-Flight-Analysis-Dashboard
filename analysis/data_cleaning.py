
import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("dataset/aviation_flight_dataset_1000.csv")

print("=" * 50)
print("AVIATION DATA CLEANING")
print("=" * 50)

# 1. Check initial dataset
print("\nOriginal Dataset Shape:", df.shape)

# 2. Convert Flight_Date into datetime format
df["Flight_Date"] = pd.to_datetime(df["Flight_Date"])

# 3. Check and remove duplicate records
duplicates = df.duplicated().sum()
df = df.drop_duplicates()

print("\nDuplicate Records Removed:", duplicates)

# 4. Handle missing values
# Preserve missing actual times and delays for cancelled flights.
# Remove missing values only from non-cancelled flights if any exist.

non_cancelled = df["Cancelled"] == 0

delay_columns = [
    "Departure_Delay_Minutes",
    "Arrival_Delay_Minutes"
]

for col in delay_columns:
    missing = df.loc[non_cancelled, col].isnull().sum()
    if missing > 0:
        df.loc[non_cancelled, col] = (
            df.loc[non_cancelled, col]
            .fillna(df.loc[non_cancelled, col].median())
        )

# 5. Standardize categorical text
categorical_columns = [
    "Airline_Name",
    "Airline_Code",
    "Origin_Airport",
    "Destination_Airport"
]

for col in categorical_columns:
    df[col] = df[col].str.strip()

# 6. Verify cancellation records
print("\nCancelled Flights:", (df["Cancelled"] == 1).sum())
print("Completed Flights:", (df["Cancelled"] == 0).sum())

# 7. Check remaining missing values
print("\nRemaining Missing Values:")
print(df.isnull().sum())

# 8. Save cleaned dataset
df.to_csv("dataset/aviation_cleaned.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned dataset saved successfully!")
