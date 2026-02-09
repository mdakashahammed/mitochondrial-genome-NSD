import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("mitochondrial_species_final_NSD.csv")
df = df[df["Group"] != "Unknown"]

COLORS = {
    "Animal": "#D55E00",
    "Fungi": "#E69F00",
    "Protist": "#009E73",
    "Plant": "#0072B2"
}

order = ["Plant", "Fungi", "Protist", "Animal"]

plt.figure(figsize=(7, 4.5))

sns.violinplot(
    data=df,
    x="Group",
    y="GC_percent",
    order=order,
    palette=COLORS,
    inner="quartile",   # median + IQR
    cut=0,
    linewidth=1.2,
    saturation=0.9
)

plt.ylabel("Mitochondrial GC content (%)")
plt.xlabel("Organismal group")

plt.title(
    "Distribution of mitochondrial GC content by organismal group",
    fontsize=12
)

plt.tight_layout()

# High-resolution export
plt.savefig("Figure_GC_content_violinplot.pdf", format="pdf")
plt.savefig("Figure_GC_content_violinplot.png", dpi=600, bbox_inches="tight")

plt.show()
