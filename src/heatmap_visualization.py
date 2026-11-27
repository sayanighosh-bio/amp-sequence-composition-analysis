# Source: Sayani Ghosh, M.Tech dissertation (2024), Appendix 8.6, pp. 48–49.
# Archival transcription of illustrative code; not the full historical analysis.

# Printed integer literals 06 and 01 are transcribed as 6 and 1 for Python 3.
import numpy as np
import matplotlib.pyplot as plt

# Example dipeptide data (replace with your actual data)
dipeptides = ['A', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P',
'Q', 'R', 'S', 'T', 'V', 'W', 'Y']
abundance_data = [
    [104, 48, 17, 36, 21, 71, 50, 57, 96, 93, 82, 99, 175, 90, 81, 45, 80, 50,
99, 109],
    [417, 398, 194, 174, 68, 50, 161, 292, 839, 33, 79, 6, 37, 149, 52, 52,
362, 383, 105, 34],
    [20, 91, 102, 86, 44, 99, 58, 162, 263, 21, 55, 88, 17, 81, 111, 163, 27,
17, 88, 96],
    [20, 17, 106, 116, 98, 28, 93, 17, 30, 203, 47, 115, 76, 78, 20, 37, 68,
140, 34, 59],
    [19, 28, 98, 77, 29, 51, 100, 220, 414, 68, 61, 131, 256, 92, 27, 251,
149, 19, 63, 63],
    [81, 590, 178, 51, 64, 71, 27, 71, 122, 33, 25, 38, 18, 39, 66, 75, 109,
74, 223, 465],
    [114, 227, 57, 109, 91, 279, 112, 140, 121, 16, 28, 69, 72, 58, 159, 127,
75, 174, 20, 54],
    [55, 343, 163, 121, 286, 75, 124, 37, 68, 479, 75, 226, 49, 59, 326, 42,
22, 21, 58, 105],
    [78, 618, 361, 355, 363, 933, 211, 861, 113, 824, 110, 51, 15, 62, 37,
470, 59, 64, 106, 20],
    [67, 364, 294, 219, 50, 73, 121, 40, 93, 92, 100, 30, 625, 177, 39, 77,
64, 38, 172, 98],
    [148, 66, 96, 39, 30, 152, 10, 72, 126, 82, 37, 55, 39, 47, 73, 69, 59,
60, 30, 35],
    [34, 29, 114, 101, 75, 44, 88, 19, 315, 38, 71, 16, 162, 147, 22, 13, 43,
94, 74, 112],
    [95, 351, 106, 93, 64, 107, 97, 324, 41, 95, 44, 74, 334, 18, 1, 38, 99,
32, 101, 129],
    [28, 21, 62, 112, 106, 93, 96, 146, 193, 157, 23, 99, 122, 140, 86, 159,
139, 120, 52, 66],
    [24, 45, 220, 144, 261, 68, 166, 30, 44, 35, 72, 34, 79, 169, 78, 33, 17,
272, 140, 154],
    [42, 47, 163, 130, 22, 90, 164, 90, 59, 58, 79, 106, 27, 153, 327, 32,
245, 36, 116, 14],
    [36, 66, 96, 109, 15, 28, 97, 30, 63, 38, 47, 125, 24, 122, 78, 107, 18,
41, 83, 112],
    [43, 55, 157, 123, 24, 76, 106, 32, 63, 545, 52, 28, 240, 36, 243, 31, 91,
101, 123, 12],

    [123, 89, 46, 62, 44, 83, 24, 114, 79, 122, 21, 95, 97, 59, 111, 16, 73,
99, 28, 27],
    [112, 16, 66, 76, 97, 48, 47, 102, 86, 55, 27, 122, 129, 54, 21, 27, 132,
103, 27, 101]
    ]

# Convert data to a NumPy array
abundance_array = np.array(abundance_data)

# Create a color intensity plot using Matplotlib
plt.figure(figsize=(10, 6))
plt.imshow(abundance_array, cmap='magma', origin='lower')

# Add labels and title
plt.xticks(np.arange(len(dipeptides)), dipeptides, rotation=90)
plt.yticks(np.arange(len(dipeptides)), dipeptides)
plt.xlabel('X-axis Amino acids')
plt.ylabel('Y-axis Amino acids')
plt.title('Color Intensity Plot of Dipeptide Abundance')

# Add color bar legend
cbar = plt.colorbar()
cbar.set_label('Abundance')

plt.show()
