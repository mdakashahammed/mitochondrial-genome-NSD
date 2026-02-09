
df.groupby("Group")["GC_percent"].describe()


df.groupby("Group")[
    ["Total_genes"]
].describe()



df.groupby("Group")[
    ["Protein_coding_genes", "tRNA_genes", "rRNA_genes"]
].describe()


