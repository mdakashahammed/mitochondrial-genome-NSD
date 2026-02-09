import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("mitochondrial_species_final_NSD.csv")
df = df[df["Group"] != "Unknown"]

COLORS = {
    "Animal": "#D55E00",
    "Fungi": "#E69F00",
    "Protist": "#009E73",
    "Plant": "#0072B2"
}

groups = ["Animal", "Fungi", "Protist", "Plant"]

fig, axes = plt.subplots(
    len(groups), 1,
    figsize=(8, 10),
    sharex=True,
    sharey=True
)

for ax, group in zip(axes, groups):
    subset = df[df["Group"] == group]

    ax.scatter(
        subset["Genome_length_bp"],
        subset["Total_genes"],
        alpha=0.6,
        color=COLORS[group],
        edgecolor="black",
        linewidth=0.3
    )

    ax.set_xscale("log")
    ax.set_ylabel("Total gene count")
    ax.set_title(group, loc="left", fontweight="bold")

axes[-1].set_xlabel("Genome length (bp, log scale)")

plt.suptitle(
    "Genome length versus total mitochondrial gene count",
    fontsize=13,
    y=0.98
)

plt.tight_layout()

# Save high-resolution outputs before showing
plt.savefig(
    "Figure_genome_length_gene_count_scatter.pdf",
    format="pdf",
    bbox_inches="tight"
)
plt.savefig(
    "Figure_genome_length_gene_count_scatter.png",
    dpi=600,
    bbox_inches="tight"
)

plt.show()