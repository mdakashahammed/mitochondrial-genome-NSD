from Bio import Entrez, SeqIO
from Bio.SeqUtils import gc_fraction
import pandas as pd
import time

Entrez.email = "your_email@example.com"

# Load metadata
df = pd.read_csv("mitochondrial_species_representatives_with_group.csv")

feature_rows = []
fasta_records = []

for acc in df["Accession"]:
    try:
        handle = Entrez.efetch(
            db="nuccore",
            id=acc,
            rettype="fasta",
            retmode="text"
        )
        record = SeqIO.read(handle, "fasta")

        # Store FASTA record
        fasta_records.append(record)

        # Compute sequence features
        feature_rows.append({
            "Accession": acc,
            "Genome_length_bp": len(record.seq),
            "GC_percent": round(gc_fraction(record.seq) * 100, 2)
        })

        time.sleep(0.3)  # NCBI-friendly

    except Exception as e:
        print(f"[WARN] Failed to retrieve {acc}: {e}")

# Save sequence features
pd.DataFrame(feature_rows).to_csv(
    "mitochondrial_sequence_features_gc.csv",
    index=False
)

# Save FASTA file
SeqIO.write(
    fasta_records,
    "mitochondrial_species_representatives.fasta",
    "fasta"
)

print("STEP 6 COMPLETE")
print(f"FASTA sequences saved: {len(fasta_records)}")
print(f"Feature rows saved: {len(feature_rows)}")
