import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (update with your file path)
df = pd.read_csv("Placement_Data_Full_Class.csv")

# Group by degree specialization and placement status
degree_placement = df.groupby('degree_t')['status'].value_counts().unstack().fillna(0)

# Calculate placement rate percentage
degree_placement['Placement Rate (%)'] = (degree_placement['Placed'] / 
                                          (degree_placement['Placed'] + degree_placement['Not Placed'])) * 100

# Sort by placement rate
degree_placement = degree_placement.sort_values(by='Placement Rate (%)', ascending=False)

# Plot bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x=degree_placement.index, y=degree_placement['Placement Rate (%)'], palette="viridis")
plt.title("Most Demanded Degree Specialization by Corporates")
plt.xlabel("Degree Specialization")
plt.ylabel("Placement Rate (%)")
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

print(degree_placement)