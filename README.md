# Database search and annotation: human insulin precursor

## Aim
Search a public protein database with a query sequence, then interpret and annotate the hits.

## Query
Human insulin precursor, 110 amino acids (UniProt P01308), in `query.fasta`.

## Search parameters
| Parameter | Value |
|---|---|
| Tool | NCBI BLASTP (web) |
| Database | swissprot (non-redundant UniProtKB/Swiss-Prot) |
| Date of search | 31 December 2026 |
| Request ID | KBVXTTHE014 |
| Max target sequences | 100 (100 hits returned) |
| Score adjustment | Compositional matrix adjust |
| Expect threshold | 0.05 |
| Word size | 5 |
| Scoring matrix | BLOSUM62 |
| Gap costs (existence, extension) | 11, 1 |
| Low-complexity filter | off (filter string F) |
| Window size | 40 |
| Composition-based statistics | 2 |
| Database posted | 17 December 2026 |
| Database size | 488,044 sequences, 186,244,593 letters |
| Entrez query | none |

Source: the BLAST Search Summary, saved as `results/search_summary.png`.

## Summary of the 100 hits
| Family | Hits |
|---|---|
| Insulin | 80 |
| Human insulin isoform 2 | 1 |
| Insulin-like protein | 2 |
| IGF-I | 8 |
| IGF-II | 8 |
| IGF, type not stated | 1 |

## Annotation table of selected best and representative matches
B, C and A show identical residues in each region of the query: B chain (25-54), C peptide (57-87), A chain (90-110).

| Rank | Accession | Organism | Family | E value | Cover | Identity | B | C | A | Annotation |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P01308.1 | *Homo sapiens* | Insulin | 2e-76 | 100% | 100.00% | 30/30 | 31/31 | 21/21 | Self-hit (positive control) |
| 2 | Q8HXV2.1 | *Pongo pygmaeus* | Insulin | 8e-76 | 100% | 99.09% | 30/30 | 31/31 | 21/21 | Ortholog, high |
| 3 | P30410.1 | *Pan troglodytes* | Insulin | 1e-75 | 100% | 98.18% | 30/30 | 31/31 | 21/21 | Ortholog, high |
| 4 | P30406.1 | *Macaca fascicularis* | Insulin | 1e-74 | 100% | 98.18% | 30/30 | 30/31 | 21/21 | Ortholog, high |
| 5 | P30407.1 | *Chlorocebus aethiops* | Insulin | 4e-74 | 100% | 97.27% | 30/30 | 30/31 | 21/21 | Ortholog, high |
| 6 | P01323.1 | *Rattus norvegicus* | Insulin | 3e-56 | 100% | 82.73% | 27/30 | 22/31 | 20/21 | Ortholog with lineage duplication, high |
| 10 | P01321.1 | *Canis lupus familiaris* | Insulin | 3e-55 | 100% | 88.18% | 29/30 | 23/31 | 21/21 | Ortholog, high |
| 11 | P01326.1 | *Mus musculus* | Insulin | 5e-55 | 100% | 81.82% | 27/30 | 22/31 | 20/21 | Ortholog with lineage duplication, high |
| 16 | P01325.1 | *Mus musculus* | Insulin | 5e-49 | 100% | 78.18% | 27/30 | 19/31 | 20/21 | Ortholog with lineage duplication, high |
| 19 | P01315.2 | *Sus scrofa* | Insulin | 6e-40 | 100% | 85.45% | 29/30 | 20/31 | 21/21 | Ortholog, high |
| 20 | P67970.1 | *Gallus gallus* | Insulin | 3e-39 | 100% | 63.64% | 26/30 | 7/31 | 18/21 | Ortholog, high |
| 29 | F8WCM5.1 | *Homo sapiens* | Insulin isoform 2 | 2e-31 | 56% | 100.00% | 30/30 | 6/31 | not aligned | Alternative product of the INS locus, not an ortholog |
| 50 | O73727.1 | *Danio rerio* | Insulin | 1e-19 | 75% | 48.89% | 22/30 | 5/31 | 14/21 | Probable ortholog, supported by six cysteines |
| 83 | P33712.2 | *Canis lupus familiaris* | IGF-I | 3e-08 | 90% | 36.36% | 14/30 | 3/31 | 11/21 | Paralog (IGF-I), not insulin |
| 91 | P01344.1 | *Homo sapiens* | IGF-II | 2e-07 | 94% | 33.98% | 12/30 | 2/31 | 12/21 | Paralog (IGF-II), not insulin |

All 100 hits are in `results/all_hits_annotated.csv`.

## Interpretation
**The query is identified as preproinsulin.** It matches human P01308 over its full length at 100% identity (E = 2e-76). This is expected, because the query is that record. The same hit also carries the gorilla entry (Q6YK33.1), since the two sequences are identical. A table with one row per hit therefore hides gorilla.

**Close orthologs.** The next four hits are primate insulins (97-99% identity). Their B and A chains are identical to the human ones, and the few changes are in the signal peptide or C peptide.

**Conservation differs by region.** In more distant vertebrates, the A and B chains stay much more similar than the C peptide. Chicken keeps 26/30 B and 18/21 A residues, but only 7/31 of the C peptide. This fits their roles: A and B form the mature hormone, while the C peptide is removed during processing. The six cysteines that form insulin's disulfide bonds are present in 97 of 100 hits. The exceptions are the isoform 2 record (partial alignment), a rodent entry with five, and the cowpea record (residues unresolved).

**Two genes in rat and mouse.** Both have Ins1 and Ins2, so each species appears twice.

**Paralogs.** IGF-I and IGF-II first appear at rank 83, with 31-37% identity and gapped alignments. They share insulin's family and cysteine pattern but are different proteins. Some true insulins score no better than these IGFs (short mature-chain records such as *Proechimys*, E = 8e-08), so E value alone does not separate insulin from IGF. The record name and alignment pattern are needed too.

**Coverage needs care.** Many records contain only the mature B and A chains (about 51 residues). Their alignments skip the C peptide, which lowers coverage and identity without implying a different function.

**Ranking is not the same as identity.** Pig has 85% identity but ranks 19th, below rat insulin at 83%. Hits are ordered by alignment score, not percent identity.

**Cowpea hit (P83770).** A plant record matches the A and B chains (E = 2e-17). It was reported in 2003 as a cowpea protein with homology to bovine insulin. It is a short peptide sequence with unresolved residues (X). I treat it as unconfirmed: this search cannot show that plants have an insulin gene, or rule out contamination.

## Conclusion
The query is a vertebrate insulin precursor. The function (a hormone that lowers blood glucose) is assigned from homology to annotated Swiss-Prot records and known insulin biology, not from any experiment in this work.

## Limitations
- The result list reached the 100-sequence cap, with the last E value at 1e-06, far below the 0.05 threshold, so further related sequences were probably cut off.
- Swiss-Prot holds reviewed entries only, so many species are missing.
- Orthology is inferred from similarity and record names. No phylogenetic tree was built.
- The region boundaries are those of human preproinsulin and are applied to other species through the alignment.

## Files
| File | Contents |
|---|---|
| `annotation_table.csv` | Selected matches with annotations |
| `results/KBVXTTHE014-Alignment.txt` | Raw BLAST report |
| `results/KBVXTTHE014-Descriptions.csv` | Raw hit table |
| `results/search_summary.png` | Screenshot of the search parameters |
| `results/all_hits_annotated.csv` | All 100 hits with per-region identity |
| `p.py`, `build.py` | Scripts used for the region comparison and tables (file paths need editing to rerun) |

## Sources
- NCBI BLAST: https://blast.ncbi.nlm.nih.gov/
- UniProt P01308: https://www.uniprot.org/uniprotkb/P01308
- Venancio et al. (2003), cowpea insulin-like protein: https://doaj.org/article/a8209d6e82b64f0aa870f24276c2c5ac
