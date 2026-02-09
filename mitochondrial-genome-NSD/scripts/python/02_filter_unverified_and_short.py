import pandas as pd

# Load raw metadata
df = pd.read_csv("mitochondrial_metadata_raw.csv")

# Terms indicating low-confidence or incomplete records
exclude_terms = [
    "unverified",
    "partial",
    "scaffold",
    "contig",
    "predicted",
    "hypothetical"
]

# Filter 1: remove records with problematic annotations in title
mask_title = ~df["Title"].str.lower().str.contains(
    "|".join(exclude_terms),
    na=False
)

# Filter 2: remove implausibly short mitochondrial genomes (< 5000 bp)
df["Length"] = pd.to_numeric(df["Length"], errors="coerce")
mask_length = df["Length"] >= 5000

# Apply both filters
df_clean = df[mask_title & mask_length].reset_index(drop=True)

# Save cleaned metadata
df_clean.to_csv(
    "mitochondrial_metadata_verified.csv",
    index=False
)

print("FILTERING COMPLETE")
print(f"Original records: {len(df)}")
print(f"After title-based filtering: {mask_title.sum()}")
print(f"After length filtering (>=5 kb): {len(df_clean)}")
print(f"Removed short sequences (<5 kb): {(df['Length'] < 5000).sum()}")
