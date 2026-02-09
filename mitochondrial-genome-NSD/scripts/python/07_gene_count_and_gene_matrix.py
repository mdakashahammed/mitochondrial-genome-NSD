
from Bio import Entrez, SeqIO
import pandas as pd
import time
import re

# Configuration
Entrez.email = "your_email@example.com"
BATCH_SIZE = 50
NCBI_DELAY = 1.0

# Helper functions
def normalize_gene_name(name):
    """Standardize gene names for consistency."""
    name = name.upper()
    name = re.sub(r"[^A-Z0-9]", "_", name)
    return name


# Load metadata
df = pd.read_csv("mitochondrial_species_representatives.csv")
accessions = df["Accession"].astype(str).tolist()

gene_sets = {}        # Accession -> set of genes
gene_count_rows = [] # Per-genome gene counts
all_genes = set()


# Retrieve and parse GenBank records
for i in range(0, len(accessions), BATCH_SIZE):
    batch = accessions[i:i + BATCH_SIZE]

    try:
        handle = Entrez.efetch(
            db="nuccore",
            id=",".join(batch),
            rettype="gb",
            retmode="text"
        )
        records = list(SeqIO.parse(handle, "genbank"))
    except Exception as err:
        print(f"[WARN] Failed to retrieve batch starting at {i}: {err}")
        time.sleep(NCBI_DELAY)
        continue

    for record in records:
        try:
            cds_genes = set()
            trna_count = 0
            rrna_count = 0

            for feature in record.features:
                if feature.type == "CDS":
                    gene_name = None
                    if "gene" in feature.qualifiers:
                        gene_name = feature.qualifiers["gene"][0]
                    elif "product" in feature.qualifiers:
                        gene_name = feature.qualifiers["product"][0]

                    if gene_name:
                        gene_name = normalize_gene_name(gene_name)
                        cds_genes.add(gene_name)
                        all_genes.add(gene_name)

                elif feature.type == "tRNA":
                    trna_count += 1

                elif feature.type == "rRNA":
                    rrna_count += 1

            gene_sets[record.id] = cds_genes

            gene_count_rows.append({
                "Accession": record.id,
                "Protein_coding_genes": len(cds_genes),
                "tRNA_genes": trna_count,
                "rRNA_genes": rrna_count,
                "Total_genes": len(cds_genes) + trna_count + rrna_count
            })

        except Exception as err:
            print(f"[WARN] Parsing failed for {record.id}: {err}")
            gene_sets[record.id] = set()

    print(f"Processed {min(i + BATCH_SIZE, len(accessions))} / {len(accessions)}")
    time.sleep(NCBI_DELAY)

# Save gene counts
gene_counts_df = pd.DataFrame(gene_count_rows)
gene_counts_df.to_csv(
    "mitochondrial_gene_counts.csv",
    index=False
)

# Build presence/absence matrix
gene_list = sorted(all_genes)
matrix_rows = []

for acc in accessions:
    row = {"Accession": acc}
    present = gene_sets.get(acc, set())

    for gene in gene_list:
        row[gene] = 1 if gene in present else 0

    matrix_rows.append(row)

gene_matrix_df = pd.DataFrame(matrix_rows)

gene_matrix_df.to_csv(
    "mitochondrial_conserved_gene_presence_absence.csv",
    index=False
)

print("STEP 8 COMPLETE")
print(f"Genomes processed: {len(gene_sets)}")
print(f"Unique genes detected: {len(gene_list)}")
