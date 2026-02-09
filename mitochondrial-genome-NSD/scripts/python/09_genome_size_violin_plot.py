import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("mitochondrial_species_final_NSD.csv")
df = df[df["Group"] != "Unknown"]

COLORS = {
    "Animal": "#D55E00",
    "Fungi": "#E69F00",
    "Protist": "#009E73",
    "Plant": "#0072B2"
}

groups = ["Animal", "Fungi", "Protist", "Plant"]

bins = np.logspace(
    np.log10(df["Genome_length_bp"].min()),
    np.log10(df["Genome_length_bp"].max()),
    40
)

fig, axes = plt.subplots(
    len(groups), 1,
    figsize=(8, 10),
    sharex=True
)

for ax, group in zip(axes, groups):
    subset = df[df["Group"] == group]

    ax.hist(
        subset["Genome_length_bp"],
        bins=bins,
        density=True,
        color=COLORS[group],
        edgecolor="black",
        linewidth=0.5,
        alpha=0.85
    )

    ax.set_xscale("log")
    ax.set_ylabel("Density")
    ax.set_title(group, loc="left", fontweight="bold")

axes[-1].set_xlabel("Mitochondrial genome size (bp, log scale)")

plt.suptitle(
    "Distribution of mitochondrial genome sizes across major organismal groups",
    fontsize=13,
    y=0.98
)

plt.tight_layout()

# -------- SAVE HIGH-RES FIGURES --------
plt.savefig(
    "Figure_mitochondrial_genome_size_distribution.pdf",
    format="pdf"
)

plt.savefig(
    "Figure_mitochondrial_genome_size_distribution.png",
    dpi=600,
    bbox_inches="tight"
)

plt.show()