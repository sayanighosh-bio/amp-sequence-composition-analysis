# Source: Sayani Ghosh, M.Tech dissertation (2024), Appendix 8.7, pp. 49–50.
# Archival transcription of illustrative code; not the full historical analysis.

from Bio.Seq import Seq
from collections import Counter

# Example peptide sequences
peptides = ["GLWSKIKEVGKEAAKAAAKAAGKAALGAVSEAV",
"YVPLPNVPQPGRRPFPTFPGQGPFNPKIKWPQGY",
"DGVKLCDVPSGTWSGHCGSSSKCSQQCKDREHFAYGGACHYQFPSVKCFCKRQC",
"NLCERASLTWTGNCGNTGHCDTQCRNWESAKHGACHKRGNWKCFCYFDC",
"VFIDILDKVENAIHNAAQVGIGFAKPFEKLINPK", "GNNRPVYIPQPRPPHPRI",
"GNNRPVYIPQPRPPHPRL", "RLCRIVVIRVCR",
"RFRPPIRRPPIRPPFYPPFRPPIRPPIFPPIRPPFRPPLGPFP",
"RRIRPRPPRLPRPRPRPLPFPRPGPRPIPRPLPFPRPGPRPIPRPLPFPRPGPRPIPRPL",
"WNPFKELERAGQRVRDAVISAAPAVATVGQAAAIARG", "GLFDIIKKIAESI"]

# Extract tripeptides
tripeptide = [str(Seq(pep[i:i+3])) for pep in peptides for i in
range(len(pep)-2)]


# Count occurrences
tripeptide_counts = Counter(tripeptide)

# Print the tripeptides and their frequencies
print("Tripeptide Frequencies:")
for tripeptide, count in tripeptide_counts.items():
    print(f"{tripeptide}: {count}")
