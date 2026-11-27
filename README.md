# Antimicrobial Peptide Sequence Composition Analysis

Historical research portfolio | M.Tech Biotechnology, NIT Durgapur | May 2024

## Research overview

This repository documents the sequence-composition component of Sayani Ghosh's M.Tech dissertation, *Sequence-based analysis of antimicrobial peptide databases to design a novel peptide with potent antibacterial activity*, supervised by Dr. Sudipta Mondal at the National Institute of Technology Durgapur.

The original study examined amino acid composition (AAC), dipeptide composition (DPC) and tripeptide composition (TPC) in curated antimicrobial peptide datasets from APD and DRAMP. The historical datasets comprised 5,447 natural and 1,618 synthetic peptide sequences. See the [companion dataset-curation repository](https://github.com/sayanighosh-bio/amp-dataset-curation).

## Documented analyses

| Analysis | Feature space | Dataset studied | Thesis section |
| --- | ---: | --- | --- |
| AAC | 20 residues | Natural and synthetic | 5.2 |
| DPC | 400 pairs | Natural and synthetic | 5.3 |
| TPC | 8,000 triplets | Natural | 5.4 |

## Original research figures

### Amino acid composition (AAC)

![Graph 1: natural AMP composition](figures/graph_01_natural_aac.png)

*Graph 1, printed p. 22. Natural AMP amino acid occurrence percentages, as reported in the dissertation.*

![Graph 2: synthetic AMP composition](figures/graph_02_synthetic_aac.png)

*Graph 2, printed p. 23. Synthetic AMP amino acid occurrence percentages.*

### Dipeptide composition (DPC)

![Graph 3: natural DPC](figures/graph_03_natural_dpc.png)

*Graph 3, printed p. 24. Original abundance heatmap for natural AMPs.*

![Graph 4: synthetic DPC](figures/graph_04_synthetic_dpc.png)

*Graph 4, printed p. 25. Original abundance heatmap for synthetic AMPs.*

### Tripeptide composition (TPC)

![Graph 5: natural TPC](figures/graph_05_natural_tpc.png)

*Graph 5, printed p. 26. Original abundance visualization for 8,000 possible tripeptide combinations.*

[Original tripeptide grid illustration (Figure 12, p. 27)](figures/figure_12_tripeptide_grid.png)

All figures above are cropped from the 2024 dissertation PDF, not regenerated plots. Historical result tables are preserved as images in [results/](results/).

## Repository contents

| Path | Description |
| --- | --- |
| `src/` | Transcribed illustrative Python snippets, Appendix 8.4–8.7 |
| `figures/` | Graphs 1–5 and Figure 12 from the dissertation |
| `results/` | Original Tables 3–6, as cropped images |
| `docs/methodology.md` | Historical methodology and interpretation limits |
| `docs/source_notes.md` | Page-level source map and editorial notes |
| `requirements.txt` | Unpinned libraries imported by appendix examples |
| `CITATION.cff` | Dissertation citation metadata |

## Code and reproducibility

The Python files preserve the examples printed in the thesis. The substring example illustrates counting rather than implementing a complete AAC analysis. The DPC and TPC snippets count occurrences in example sequences; the plotting snippet uses a hard-coded illustrative matrix. The original source datasets, analysis spreadsheets and complete standalone scripts are unavailable. The thesis also reports historical manual spreadsheet steps. No original results have been recalculated, no new experiments have been performed, and the original software environment has not been reconstructed. Syntax was checked without executing analyses. No GraphPad software or project files are included.

The reported observations are descriptive; abundance alone does not establish antibacterial potency, selectivity or a causal relationship with biological activity.

## Citation and provenance

Ghosh, S. (2024). *Sequence-based analysis of antimicrobial peptide databases to design a novel peptide with potent antibacterial activity*. M.Tech dissertation, Department of Biotechnology, National Institute of Technology Durgapur, India. Supervisor: Dr. Sudipta Mondal.

This portfolio edition was organized in November 2026 from the supplied 2024 dissertation. Research authorship is attributed to the dissertation author; the repository contains later transcription and documentation work. See [source notes](docs/source_notes.md).

No new license is granted by this archival edition. Rights in third-party material remain with their respective owners.

## Companion Research Repositories

- [Antimicrobial Peptide Dataset Curation](https://github.com/sayanighosh-bio/amp-dataset-curation)
- [Peptide Spaced Residue Analysis](https://github.com/sayanighosh-bio/peptide-spaced-residue-analysis)

[View full academic research portfolio](https://github.com/sayanighosh-bio)
