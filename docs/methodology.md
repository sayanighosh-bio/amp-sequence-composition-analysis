# Historical methodology

Source: dissertation sections 4.2.2 A–C (printed pp. 17–18), 5.2–5.4 (pp. 22–28), and Appendix 8.4–8.7 (pp. 47–50).

## AAC

The thesis describes counting each of the 20 standard amino acid residues across each of the natural and synthetic datasets, and displaying relative occurrence percentages grouped by residue properties. Appendix 8.4 is a generic substring-count example; it is not the full AAC workflow. The original graphs are preserved as images.

## DPC

The thesis describes 400 possible ordered pairs of standard amino acids, frequency counting in both datasets, recording results in spreadsheets and displaying abundance matrices using NumPy and Matplotlib. Appendix 8.5 counts overlapping adjacent pairs within individual example sequences. Appendix 8.6 shows a plotting example with manually supplied values.

## TPC

The thesis describes 8,000 possible ordered triplets, counting and normalizing frequencies for the natural dataset, and arranging them in a spreadsheet grid with the first and second residues on the axes and the third residue represented within each cell. Appendix 8.7 counts adjacent triplets within example sequences; it does not implement the normalization or spreadsheet visualization.

## Interpretation and limitations

The dissertation compares residue and short-sequence abundance across its AMP datasets. The figures and tables are historical descriptive results, not independently verified activity measurements. Full input files, normalization implementation and software versions are unavailable. The archive makes no claim that abundance establishes antibacterial activity or that the original results can be reproduced from these example snippets alone.
