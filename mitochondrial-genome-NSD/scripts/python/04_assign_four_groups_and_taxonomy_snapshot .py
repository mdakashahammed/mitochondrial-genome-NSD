# It will create two csv

from Bio import Entrez
import pandas as pd
import time

Entrez.email = "mdakashmbstu@gmail.com"

# Load species-level representative dataset
df = pd.read_csv("mitochondrial_species_representatives.csv")

groups = []
taxonomy_rows = []

def extract_rank(lineage_ex, rank):
    for item in lineage_ex:
        if item["Rank"] == rank:
            return item["ScientificName"]
    return None

for taxid in df["TaxID"]:
    try:
        handle = Entrez.efetch(
            db="taxonomy",
            id=int(taxid),
            retmode="xml"
        )
        record = Entrez.read(handle)[0]

        lineage_str = record.get("Lineage", "").lower()
        lineage_ex = record.get("LineageEx", [])

        # -------- Assign 4 major groups --------
        if "metazoa" in lineage_str or "animalia" in lineage_str:
            group = "Animal"
        elif "viridiplantae" in lineage_str or "plantae" in lineage_str:
            group = "Plant"
        elif "fungi" in lineage_str:
            group = "Fungi"
        else:
            group = "Protist"

        # Store group
        groups.append(group)

        # -------- Store full taxonomy snapshot --------
        taxonomy_rows.append({
            "TaxID": taxid,
            "ScientificName": record.get("ScientificName"),
            "Rank": record.get("Rank"),
            "Lineage": record.get("Lineage"),
            "Superkingdom": extract_rank(lineage_ex, "superkingdom"),
            "Kingdom": extract_rank(lineage_ex, "kingdom"),
            "Phylum": extract_rank(lineage_ex, "phylum"),
            "Class": extract_rank(lineage_ex, "class"),
            "Order": extract_rank(lineage_ex, "order"),
            "Family": extract_rank(lineage_ex, "family"),
            "Genus": extract_rank(lineage_ex, "genus")
        })

        time.sleep(0.2)  # NCBI-friendly

    except Exception:
        groups.append("Unknown")
        taxonomy_rows.append({
            "TaxID": taxid,
            "ScientificName": None,
            "Rank": None,
            "Lineage": None,
            "Superkingdom": None,
            "Kingdom": None,
            "Phylum": None,
            "Class": None,
            "Order": None,
            "Family": None,
            "Genus": None
        })

# Add group column
df["Group"] = groups

# Save dataset with group assignment
df.to_csv(
    "mitochondrial_species_representatives_with_group.csv",
    index=False
)

# Save full taxonomy snapshot
taxonomy_df = pd.DataFrame(taxonomy_rows)
taxonomy_df.to_csv(
    "taxonomy_full_snapshot.csv",
    index=False
)

print("STEP COMPLETE")
print("Group counts:")
print(df["Group"].value_counts())
print("Taxonomy snapshot saved to taxonomy_full_snapshot.csv")
