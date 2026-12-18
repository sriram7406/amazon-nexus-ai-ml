
import pandas as pd
import matplotlib.pyplot as plt

# Load return dataset
data = pd.read_csv(
    "data/return_prediction/customer_returns.csv"
)

# Count returned and non-returned products
return_counts = data["returned"].value_counts().sort_index()

# Create labels
labels = ["Not Returned", "Returned"]

# Create bar chart
plt.figure(figsize=(8, 5))

plt.bar(
    labels,
    [
        return_counts.get(0, 0),
        return_counts.get(1, 0)
    ]
)

plt.title("Amazon NexusAI Return Analysis")
plt.xlabel("Return Status")
plt.ylabel("Number of Products")

plt.tight_layout()

# Save chart
plt.savefig("ml/return_analysis.png")

plt.show()

print("Return visualization created successfully!")
print("Saved at: ml/return_analysis.png")
