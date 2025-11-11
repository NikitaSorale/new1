import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (update with your file path)
df = pd.read_csv("Placement_Data_Full_Class.csv")

# Convert placement status to binary
df['placed'] = df['status'].apply(lambda x: 1 if x == 'Placed' else 0)

# Calculate average percentage for placed vs not placed candidates
avg_percentages = df.groupby('placed')[['ssc_p', 'hsc_p', 'degree_p', 'etest_p', 'mba_p']].mean()

# Rename index for clarity
avg_percentages.index = ['Not Placed', 'Placed']

# Plot bar chart
avg_percentages.T.plot(kind='bar', figsize=(8, 5))
plt.title("Does Percentage Matter for Getting Placed?")
plt.xlabel("Educational Stage")
plt.ylabel("Average Percentage (%)")
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(title="Placement Status")
plt.show()

print(avg_percentages)