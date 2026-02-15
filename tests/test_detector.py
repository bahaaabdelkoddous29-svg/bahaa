from amr_vet.amr_db import load_amr_database
from amr_vet.detector import detect_amr_genes
from amr_vet.fasta import FastaRecord


def test_detects_known_gene_from_sample_db():
    db = load_amr_database("data/amr_reference.fasta")
    sample = [
        FastaRecord(
            identifier="dog_001",
            description="urine isolate",
            sequence="ATGAGTATTCAACATTTCCGTGTCGCCCTTATTCCCTTTTTTGCGGCATTTTGCCTTCCTGTTTTTGCTCACCCAGAAACGCTGGTGAAAGTA",
        )
    ]

    hits = detect_amr_genes(sample, db, min_identity=0.9, min_coverage=0.8)

    assert hits
    assert hits[0].gene == "blaTEM-1"
