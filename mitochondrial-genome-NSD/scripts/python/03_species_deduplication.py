import pandas as pd

df = pd.read_csv("mitochondrial_metadata_verified.csv")
df["Length"] = pd.to_numeric(df["Length"], errors="coerce")

df["Species_clean"] = (
    df["Species"].astype(str)
    .str.split().str[:2].str.join(" ")
)

df = df.sort_values("Length", ascending=False)

df = df.drop_duplicates(subset="TaxID", keep="first")
df = df.drop_duplicates(subset="Species_clean", keep="first")

df.drop(columns="Species_clean").to_csv(
    "mitochondrial_species_representatives.csv",
    index=False
)
