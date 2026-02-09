######################

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load gene presence/absence matrix
gene_matrix = pd.read_csv("mitochondrial_conserved_gene_presence_absence.csv")

# Load metadata with group information
meta = pd.read_csv("mitochondrial_species_final_NSD.csv")

# Merge group info
df = gene_matrix.merge(
    meta[["Accession", "Group"]],
    on="Accession"
)

# Remove Unknown
df = df[df["Group"] != "Unknown"]



##################

# Select top 50 genes by overall presence
top_genes = group_freq.mean(axis=1).sort_values(ascending=False).head(50)

group_freq_top = group_freq.loc[top_genes.index]


#2_Compute gene presence frequency by group

# Remove accession & group columns to isolate gene matrix
gene_cols = df.columns.difference(["Accession", "Group"])

# Compute fraction of species per group with each gene
group_freq = (
    df.groupby("Group")[gene_cols]
      .mean()      # mean of 0/1 = fraction present
      .T           # genes as rows
)

print(group_freq.head())


####################


# Plot group-level heatmap (NSD-ready)

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap

# Create a custom colormap from your existing colors
custom_cmap = LinearSegmentedColormap.from_list(
    "mito_groups",
    ["#F0F0F0", "#009E73", "#0072B2", "#E69F00", "#D55E00"],
    N=256
)

plt.figure(figsize=(6, 10))

sns.heatmap(
    group_freq_top,
    cmap=custom_cmap,
    linewidths=0.3,
    linecolor="white",
    vmin=0,
    vmax=1,
    cbar_kws={
        "label": "Fraction of species with gene",
        "shrink": 0.8
    }
)

plt.xlabel("Organismal group")
plt.ylabel("Mitochondrial gene")
plt.title(
    "Group-level conservation of mitochondrial genes",
    fontsize=12
)

plt.tight_layout()

# High-resolution export
plt.savefig(
    "Figure_gene_conservation_by_group.pdf",
    format="pdf"
)
plt.savefig(
    "Figure_gene_conservation_by_group.png",
    dpi=600,
    bbox_inches="tight"
)

plt.show()

