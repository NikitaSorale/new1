# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset (update the path to your file)
df = pd.read_csv("Placement_Data_Full_Class.csv")

# Convert placement status to binary for analysis
df['placed'] = df['status'].apply(lambda x: 1 if x == 'Placed' else 0)

# Select relevant numerical columns
numeric_cols = ['ssc_p', 'hsc_p', 'degree_p', 'etest_p', 'mba_p', 'placed']

# Calculate correlation matrix
corr = df[numeric_cols].corr()


# --- Identify correlation with placement ---
placement_corr = corr['placed'].sort_values(ascending=False)
print("Correlation with Placement:\n", placement_corr)

# --- Bar chart for correlation values ---
plt.figure(figsize=(8, 5))
placement_corr.drop('placed').plot(kind='bar')
plt.title("Factors Influencing Placement (Correlation with Placement Status)")
plt.ylabel("Correlation Coefficient")
plt.xlabel("Factors")
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()