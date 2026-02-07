from Bio.Seq import Seq
from Bio import SeqIO
from Bio.Data import CodonTable
from Bio import Align
from Bio.Align import substitution_matrices
  #-------------- punto 1 -----------------
print(CodonTable.unambiguous_rna_by_name)
for x in CodonTable.unambiguous_rna_by_name:
  print(x)

Tabla_Codones = dir(CodonTable)
for x in Tabla_Codones:
  print(x)
for x in CodonTable.unambiguous_dna_by_name:
  print(x)
tabla_estandar = CodonTable.unambiguous_dna_by_name["Standard"]
print(tabla_estandar)
     #-------------- punto 2 -----------------
Lista_Codones = list(tabla_estandar.forward_table.keys())
print(Lista_Codones)
print(len(Lista_Codones))
print(" ")

Entrada = SeqIO.read("Seq_Hemoglobina_humano.gb", "genbank")
print("Identificacion de la secuencia", Entrada.id)
print("Descripción:",Entrada.description)
print(len(Entrada))
      #-------------- punto 3 -----------------
import numpy as np
mi_cadena = ""
for i in range(147):
  i = int(61*np.random.uniform())
  #print(i)
  mi_cadena = mi_cadena + Lista_Codones [i]
  print(mi_cadena)
       #-------------- punto 4 -----------------
print("Cadena de caractéres(codonesaleatorios):",mi_cadena)
Sec_pep = Seq(mi_cadena)
print("Secuencia de aminoacidos:",Sec_pep)
plantilla_dna = Sec_pep.reverse_complement()
print(" ")
print("Secuencia reverso", plantilla_dna)
plantilla_mrna = plantilla_dna.transcribe()
print(" ")
print("Transcripción", plantilla_mrna)
secuencia_proteina = plantilla_mrna.translate()
print("Secuencia de proteina:", secuencia_proteina)
       #-------------- punto 5 -----------------
Entrada1 = SeqIO.read("sequence.gp", "genbank")
print("Identificacion de la secuencia", Entrada1.id)
print("Descripción:",Entrada1.description)
print(len(Entrada1))

        #-------------- punto 7 -----------------
GB_1 = SeqIO.read("Seq_Hemoglobina_humano.gb", "genbank")
GB_2 = secuencia_proteina

IS_1 = 0
FS_1 = 0

IS_2 = 0
FS_2 = 0

my_Seq1 = GB_1.seq
my_Seq2 = GB_2

print("Secuencia 1: ",my_Seq1)
print("Longitud", len(my_Seq1))
print("")
print("Secuencia 2: ",my_Seq2)
print("Longitud", len(my_Seq2))

aligner = Align.PairwiseAligner()
aligner.mode = 'global'
alineamientos = aligner.align(my_Seq1, secuencia_proteina)
#print("Numero de alineamientos: ",len(alineamientos))
print(alineamientos[0])
#print(len(alineamientos))
print(alineamientos[0].score)

substitution_matrices.load()
for x in substitution_matrices.load():
  print(x)
matrix = substitution_matrices.load('PAM30')
print(matrix)
aligner.substitution_matrix = matrix
print(" ")
print("Numero final de alineamientos")
#rint(len(alineamientos))
      #-------------- punto 8 -----------------
puntaje = alineamientos[0].score
K = 0.13
lam = 0.318
n= len(my_Seq1)
m= len(my_Seq2)
print(np.exp(1))
print(" ")
print("Valor de E")
E = K*m*n*np.exp(-lam*puntaje)
print(E)
print(" ")
P_Value = 1- np.exp(-E)
print("valor de P_value")
print(P_Value)