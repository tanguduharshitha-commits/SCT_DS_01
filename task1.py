import pandas as pd
import random
import matplotlib.pyplot as plt

# Number of records
rows = 1000

# Generate data
data = {
    "ID": list(range(1, rows + 1)),
    "Gender": [random.choice(["Male", "Female"]) for _ in range(rows)],
    "Age": [random.randint(1, 90) for _ in range(rows)]
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("id_gender_age.csv", index=False)

print("CSV file created successfully!")

# Plot Age Distribution
plt.hist(df["Age"], bins=10)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

