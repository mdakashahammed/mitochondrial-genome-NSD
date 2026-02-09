import pandas as pd

grouped_df = pd.read_csv("mitochondrial_species_representatives_with_group_final.csv")
seq = pd.read_csv("mitochondrial_sequence_features_gc.csv")
genes = pd.read_csv("mitochondrial_gene_counts.csv")

grouped_df.merge(seq, on="Accession")\
    .merge(genes, on="Accession")\
    .to_csv("mitochondrial_species_final_NSD.csv", index=False)