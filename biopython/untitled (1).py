
!pip install biopython
from Bio.Seq import Seq
from Bio import SeqIO
from Bio import Align
from Bio.Align import substitution_matrices
import numpy as np

GB_1 = SeqIO.read("humano.gp", "genbank")
print(" ")
print("Hemoglobina humana")
print("Identificacion de la secuencia :",GB_1.id)
print("descripcion de la secuencia :",GB_1.description )
print(" ")

GB_2 = SeqIO.read("raton.gp", "genbank")
print("Hemoglobina de raton")
print("Identificacion de la secuencia :",GB_2.id)
print("descripcion de la secuencia :",GB_2.description )
print(" ")

print("Secuencia de humano")
Secuencia_humano = GB_1.seq
print(GB_1.seq)
lon_seq_humano = len(Secuencia_humano)
print("La longuitud de la secuencia del humano es", lon_seq_humano)
print(" ")

print("Secuencia de raton")
Secuencia_raton = GB_2.seq
print(GB_2.seq)
lon_seq_raton = len(Secuencia_raton)
print("La longuitud de la secuencia del raton es", lon_seq_raton)
print(" ")

print("Proceso de alineamiento")
alineador  = Align.PairwiseAligner()
alineador.mode = "global"
alineamientos = alineador.align(Secuencia_humano, Secuencia_raton)
print("Alineamiento inicial")
print("Numero de alineamientos", len(alineamientos))
print ("Alineamientos con PAM30")
matriz = substitution_matrices.load("PAM30")
alineador.substitution_matrix = matriz
alineamientos = alineador.align(Secuencia_humano, Secuencia_raton)
print("Numero de alineamientos", len(alineamientos))
print(alineamientos[0])
puntaje = alineamientos[0].score
print("Puntaje del alineamiento", puntaje)
print(" ")

K = 0.13
lam = 0.318
#print(np.exp(1))

print(" ")
print("Valor de E")
E = K*lon_seq_humano*lon_seq_raton*np.exp(-lam*puntaje)
print(E)

print(" ")
P_Value = 1- np.exp(-E)
Print("valor de ")