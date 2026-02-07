from Bio import SeqIO
from Bio import Align
from Bio.Align import substitution_matrices
import numpy as np

# Leer secuencias de los archivos .gp
GB_1 = SeqIO.read(r"biopython/humano.gp", "genbank")
GB_2 = SeqIO.read(r"biopython/raton.gp", "genbank")

print("\nHemoglobina humana")
print("Identificación de la secuencia:", GB_1.id)
print("Descripción de la secuencia:", GB_1.description)

print("\nHemoglobina de ratón")
print("Identificación de la secuencia:", GB_2.id)
print("Descripción de la secuencia:", GB_2.description)

# Secuencia del humano
Secuencia_humano = GB_1.seq
lon_seq_humano = len(Secuencia_humano)
print("\nSecuencia de humano:")
print(Secuencia_humano)
print("La longitud de la secuencia del humano es:", lon_seq_humano)

# Secuencia del ratón
Secuencia_raton = GB_2.seq
lon_seq_raton = len(Secuencia_raton)
print("\nSecuencia de ratón:")
print(Secuencia_raton)
print("La longitud de la secuencia del ratón es:", lon_seq_raton)

# Alineamiento
alineador = Align.PairwiseAligner()
alineador.mode = "global"
alineamientos = alineador.align(Secuencia_humano, Secuencia_raton)

print("\nAlineamiento inicial:")
print("Número de alineamientos:", len(alineamientos))

# Alineamientos con PAM30
print("\nAlineamientos con PAM30")
matriz = substitution_matrices.load("PAM30")
alineador.substitution_matrix = matriz
alineamientos = alineador.align(Secuencia_humano, Secuencia_raton)

print("Número de alineamientos:", len(alineamientos))
print(alineamientos[0])

puntaje = alineamientos[0].score
print("Puntaje del alineamiento:", puntaje)

# Cálculo de E y P_value
K = 0.13
lam = 0.318

print("\nValor de E:")
E = K * lon_seq_humano * lon_seq_raton * np.exp(-lam * puntaje)
print(E)

P_Value = 1 - np.exp(-E)
print("\nValor de P_value:")
print(P_Value)
