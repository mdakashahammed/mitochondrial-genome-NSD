from Bio import Entrez
import pandas as pd
import time

Entrez.email = "your_email@example.com"

with open("accession_list.txt") as f:
    accessions = [x.strip() for x in f if x.strip()]

records = []

for acc in accessions:
    try:
        handle = Entrez.esummary(db="nuccore", id=acc, retmode="xml")
        summary = Entrez.read(handle)[0]

        title = summary.get("Title", "")
        species = " ".join(title.split()[:2])

        records.append({
            "Accession": acc,
            "Species": species,
            "Length": summary.get("Length"),
            "TaxID": summary.get("TaxId"),
            "Title": title
        })

        time.sleep(0.3)

    except Exception:
        continue

pd.DataFrame(records).to_csv(
    "mitochondrial_metadata_raw.csv", index=False
)
