
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dataset/aviation_cleaned.csv")
sns.set_theme(style="whitegrid")

# GRAPH 1: Flight count by airline
airline_counts = df["Airline_Name"].value_counts()

plt.figure(figsize=(10, 6))
sns.barplot(x=airline_counts.values, y=airline_counts.index)
plt.title("Number of Flights by Airline")
plt.xlabel("Number of Flights")
plt.ylabel("Airline")
plt.tight_layout()
plt.savefig("outputs/airline_flight_count.png")
plt.close()

# GRAPH 2: Average departure delay
delay_data = df[df["Cancelled"] == 0]

avg_delay = (
    delay_data.groupby("Airline_Name")["Departure_Delay_Minutes"]
    .mean().sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
sns.barplot(x=avg_delay.values, y=avg_delay.index)
plt.title("Average Departure Delay by Airline")
plt.xlabel("Average Delay (Minutes)")
plt.ylabel("Airline")
plt.tight_layout()
plt.savefig("outputs/average_delay_by_airline.png")
plt.close()

# GRAPH 3: Cancellation rate
cancellation_rate = (
    df.groupby("Airline_Name")["Cancelled"]
    .mean().mul(100).sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
sns.barplot(
    x=cancellation_rate.values,
    y=cancellation_rate.index
)
plt.title("Flight Cancellation Rate by Airline")
plt.xlabel("Cancellation Rate (%)")
plt.ylabel("Airline")
plt.tight_layout()
plt.savefig("outputs/cancellation_rate_by_airline.png")
plt.close()

# Print results
print("\nAverage Departure Delay by Airline:")
print(avg_delay.round(2))

print("\nCancellation Rate by Airline:")
print(cancellation_rate.round(2))

print("\nAll three graphs saved successfully!")

# Display all three graphs
from PIL import Image

graph_files = [
    "outputs/airline_flight_count.png",
    "outputs/average_delay_by_airline.png",
    "outputs/cancellation_rate_by_airline.png"
]

for graph in graph_files:
    img = Image.open(graph)
    plt.figure(figsize=(10, 6))
    plt.imshow(img)
    plt.title(graph.split("/")[-1])
    plt.axis("off")
    plt.show()
