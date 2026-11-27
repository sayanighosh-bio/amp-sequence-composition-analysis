# Source: Sayani Ghosh, M.Tech dissertation (2024), Appendix 8.5, p. 47.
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

# Extract dipeptides
dipeptide = [str(Seq(pep[i:i+2])) for pep in peptides for i in range(len(pep)-1)]

# Count occurrences
dipeptide_counts = Counter(dipeptide)

# Print the dipeptides and their frequencies
print("Dipeptide Frequencies:")
for dipeptide, count in dipeptide_counts.items():
    print(f"{dipeptide}: {count}")
