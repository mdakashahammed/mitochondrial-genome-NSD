import pandas as pd

# Load the dataset
df = pd.read_csv("mitochondrial_species_representatives_with_group.csv")

# Remove rows where 'Group' column is 'Unknown'
df_filtered = df[df['Group'] != 'Unknown']

# Save the filtered dataset
df_filtered.to_csv("mitochondrial_species_representatives_with_group_final.csv", index=False)

print("Rows with 'Unknown' in 'Group' column have been removed.")
print(f"Original rows: {len(df)}")
print(f"Filtered rows: {len(df_filtered)}")