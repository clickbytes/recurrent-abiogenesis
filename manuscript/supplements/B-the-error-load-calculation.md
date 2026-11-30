## Supplement B. The error-load calculation


Section 3.3 and the Declarations both cite this supplement, and it was absent from the working file through versions 1.9 to 2.1. Version 2.2 restores it as a specification rather than as a table, because the row-by-row values were not carried forward and inventing them would be worse than recording the gap.

**What the calculation is.** For each entity, errors per genome per copy is the product of the published per-site mutation rate and the genome length in nucleotides. Nothing else is computed. The quantity is Drake's per-genome rate, applied across replication chemistries rather than within one.

**Inputs.** Per-site rates and genome lengths from the virus compilation of Sanjuan et al. (2010) as maintained by that author online; the viroid rate of Gago et al. (2009); the bacterial and phage figures of Drake (1991). The genome size of *Escherichia coli* used in the calculation rests on general knowledge rather than on a cited record, which is stated in the verification record and should be replaced with a citation.

**What the restored supplement must contain, and does not yet.** One row per estimate, 50 in all, each carrying: entity; class; accession or strain where the compilation gives one; per-site rate with its units; genome length; the product; the unit of measurement, which is the critical column, because a rate measured per cell infection covers several rounds of copying and overstates the per-copy load; and the source row in the compilation. Until that table exists, the four aggregates below are the whole of the calculation available for checking.

A harness for the table is deposited at `analysis/error_load.py`. Run without a table it prints the schema, the sources to fill each block of rows from, and every aggregate the filled table must reproduce; run against a table it recomputes the quantity and reports each of this section's claims as satisfied or contradicted. So the outstanding work is transcription rather than reconstruction, and whoever does it will know immediately whether the result still supports what Section 3.3 says. The one row available as a worked example, the viroid at 2.5 x 10^-3 per site over 399 nucleotides, gives 0.9975 — the 1.00 this section reports.

| Class | Estimates | Median errors per genome per copy | Range |
| --- | --- | --- | --- |
| Viroid | 1 | 1.00 | 1.00 |
| RNA viruses and retroviruses | 39 | 0.20 | 0.007 to 4.6 |
| DNA viruses | 9 | 0.005 | 0.001 to 0.026 |
| Bacterium (*Escherichia coli*) | 1 | 0.0025 | 0.0025 |

Three further figures from Section 3.3 belong to the same calculation and need the same table to be checkable: six of the 50 estimates exceed one error per genome and all six are per-infection rates; of the eleven estimates measured per strand copying, the highest is the viroid at 1.00 and the next 0.70; the entities span 399 nucleotides to 4.6 megabases.

**Two cautions on the calculation itself, from the review of version 2.2.** The units are not fully commensurable: per-copy, per-infection and per-generation rates are different quantities, and the table mixes them with only the per-infection cases flagged. And repeated estimates for one entity are not independent tests, so 50 estimates do not carry the evidential weight of 50 measurements; the entity count of 28 is the better denominator. Neither caution changes the pattern the section reports, and both reduce how firmly it can be stated. *U* = 1 is not a universal threshold derived from first principles: it is where the published estimates stop, and selection, mutation effects and the organisation of replication all bear on where a given system's limit actually lies.
