# Can the third RNA in Jain et al., Fig. S20C, be followed across samples?

**30 November 2026 · Q-028 · register L3.** The public records identify the two sequencing libraries for the chosen condition. They do not identify the individual DNA molecule that gave rise to the named RNA, the first separate complementary strand, or a subsequent molecule made on that strand. This is a limit of what can be inferred from this archive. The underlying reaction history is unknown. [Jain et al., original paper](https://doi.org/10.1126/science.aay0688) · [supplement, Fig. S20B–C and legend, pp. 45–46](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/081/S-EPMC7445081/Files/NIHMS1619025-supplement-Supplement.pdf)

## One number used for two different RNA species

The third example in Fig. S20C comes from the bulk-tube condition with the alkali-treated DNA pool. The previous audit identified it as Table S5 row 457. Column B numbers the RNA species within each sample. Column C gives the authors' candidate G-strand reference, which omits some terminal nucleotides under their reporting convention. Lengths below refer to those printed references. [Table S5, Sheet1](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/081/S-EPMC7445081/Files/NIHMS1619025-supplement-Table_S5.xlsx) · [previous audit](../sources/audit/cis-trans-2026-11-30.md)

| Time point | S5 rows for this condition | S5 entry numbered 4 | S9 row | Reads in S9 and ENA | ENA run and BioSample |
| --- | --- | --- | ---: | ---: | --- |
| Day 1 | 439–442 (4 entries) | row 442, 59 nt | 71 | 4,315,340 | [SRR10059938](https://www.ebi.ac.uk/ena/browser/view/SRR10059938) · [SAMN12668358](https://www.ebi.ac.uk/ena/browser/view/SAMN12668358) |
| Day 5 | 454–468 (15 entries) | row 457, 87 nt | 72 | 6,650,968 | [SRR10059936](https://www.ebi.ac.uk/ena/browser/view/SRR10059936) · [SAMN12668359](https://www.ebi.ac.uk/ena/browser/view/SAMN12668359) |

The literal value of S5 cell C457 occurs once among the 467 published entries and zero times among the four day-1 entries for this condition. That comparison leaves open whether a rare species or an intermediate was present on day 1. To reproduce the lookup in S5, compare `LEN(C442)` with `LEN(C457)`, then evaluate `SUMPRODUCT(--EXACT(C439:C442,C457))` and `SUMPRODUCT(--EXACT(C2:C468,C457))`. To reproduce the library assignments, match the condition and day in S9 column A and the total in column N to the sample alias and read count in the ENA study report. Each total occurs once among the 71 runs. [Table S9, Sheet1](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/081/S-EPMC7445081/Files/NIHMS1619025-supplement-Table_S9.xlsx) · [ENA run report](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA563092&result=read_run&fields=run_accession,sample_accession,sample_alias,experiment_accession,library_name,read_count&format=tsv&limit=0)

## Which physical links were recorded?

| Link sought | What the source records |
| --- | --- |
| Bulk reaction to sequenced sample | The two BioSamples identify the experimental condition, format and sampling day in `source_material_id`. Each links to a distinct experiment and library. Neither record gives a common physical vessel or parent aliquot identifier. [Day-1 experiment](https://www.ebi.ac.uk/ena/browser/view/SRX6793896) · [day-5 experiment](https://www.ebi.ac.uk/ena/browser/view/SRX6793898) |
| Day 1 to day 5 | Table S8 row 18 lists both times and the tube and droplet formats. Other rows explicitly describe serial aliquots (e.g. I9–I10). I18 gives the tube volume only. The supplement specifies separate reactions at the two times for the **aggregated droplets** in Fig. 5A (p. 13). The Fig. S20 legend describes parallel tube and droplet conditions. These statements leave the vessel relationship between the two **tube** samples open. [Table S8](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/081/S-EPMC7445081/Files/NIHMS1619025-supplement-Table_S8.xlsx) · [supplement, pp. 12–13 and 45–46](https://ftp.ebi.ac.uk/pub/databases/biostudies/S-EPMC/081/S-EPMC7445081/Files/NIHMS1619025-supplement-Supplement.pdf) |
| DNA molecule to first complementary strand to its use as a template | Fig. S20C reports a partial match to a DNA source. The earlier read audit found both polarities in a subset of the day-5 library. Neither observation assigns a product to the molecule on which it was made. Even confirmed serial aliquots from one tube would leave that assignment unresolved. [Fig. S20C](https://www.ebi.ac.uk/biostudies/studies/S-EPMC7445081) · [earlier read counts and their scope](../sources/audit/cis-trans-2026-11-30.md) |

**Stopping decision.** More reads from these libraries could refine estimates of endpoint abundance or reveal an earlier occurrence. Either result is compatible with multiple histories of which strand acted as a template. Reopen this case if a record ties the selected precursor to a first separate product and tests that product's templating activity in the same traced reaction. L3 stays at level 3. This audit used the published tables, supplement and archive metadata. It includes no new FASTQ count. [Q-028](../questions/Q-028.md) · [L3 and its grading criterion](../register/L3.md)

Downloaded BioStudies files can be verified with SHA-256.

| File | SHA-256 |
| --- | --- |
| Supplement PDF | `334fc1015b91fc9a2f18873e968a1721d63800dca9aa02fc881871b8a13caff3` |
| Table S5 | `7079ea602091da647009a7b322076437c70a3b0fc105e4325ebd27019cd2fb05` |
| Table S8 | `bf9139149e98a263d206041ed2ea4f99ea214942138039f7269ddbfb2d1f66af` |
| Table S9 | `63d318fe2d5369c6af26e196ded8f483d52536dc4f2c121d747f482c9fc783db` |
