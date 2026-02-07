
#!pip install biopython
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio import SeqIO
from Bio.Data import CodonTable
import numpy as np

Tabla_Codones = CodonTable.unambiguous_dna_by_name["Standard"]
print(Tabla_Codones)
Lista_Codones = list(Tabla_Codones.forward_table.keys())
print(Lista_Codones)
print(len(Lista_Codones))

mi_cadena = ""
for i in range(150):
  i = int(61*np.random.uniform())
  
  mi_cadena = mi_cadena + Lista_Codones[i]

codones_inicio = Tabla_Codones.start_codons
print("Conjunto de codones de inicio:", codones_inicio)
codones_parada = Tabla_Codones.stop_codons
print("Conjunto de codones de parada:", codones_parada)
print("")
codon_TTG = codones_inicio[0]
codon_CTG = codones_inicio[1]
codon_ATG = codones_inicio[2]
codon_TAA = codones_parada[0]
codon_TAG = codones_parada[1]
codon_TGA = codones_parada[2]

# Buscar el codon de inicio seleccionado en la secuencia
Mi_Secuencia = mi_cadena
print("Secuencia a analizar:", Mi_Secuencia)
print("")
posicion = Mi_Secuencia.index(codon_ATG)
Mi_Secuencia_1 = Mi_Secuencia[posicion:]
print("Posición del codón de inicio:", posicion)
print("La secuencia a analizar desde el codón de inicio:", Mi_Secuencia_1)
print("Longitud de secuencia",len(Mi_Secuencia_1))
Inicio = 0
Final = 0
for i in range (0, len(Mi_Secuencia_1),3):
  codon= Mi_Secuencia_1[i:i+3]
  if codon in codones_inicio:
    print("Codon de inicio hallado", codon_ATG)
    Inicio = Mi_Secuencia_1.index(codon_ATG)
    Inicio = Inicio +3
    print(Inicio)
    print("Posición de codón de inicio", posicion)
    break

# utilizando codon de parada TAA

posicion_1 = Mi_Secuencia.index(codon_TAA)
for i in range (0, len(Mi_Secuencia_1),3):
  codon= Mi_Secuencia_1[i:i+3]
  if codon in codones_parada:
    print("Codon de parada hallado", codon_TAA)
    Final = Mi_Secuencia_1.index(codon_TAA)
    Final = Final +3
    print(Final)
    print(Mi_Secuencia_1[:Final])
    break

# utilizando codon de parada TAG

posicion_2 = Mi_Secuencia.index(codon_TAG)
for i in range (0, len(Mi_Secuencia_1),3):
  codon= Mi_Secuencia_1[i:i+3]
  if codon in codones_parada:
    print("Codon de parada hallado", codon_TAG)
    Final = Mi_Secuencia_1.index(codon_TAG)
    Final = Final +3
    print(Final)
    print(Mi_Secuencia_1[:Final])
    cadena_final = Seq(Mi_Secuencia_1[:Final])
    break

# utilizando codon de parada TGA

posicion_3 = Mi_Secuencia.index(codon_TGA)
for i in range (0, len(Mi_Secuencia_1),3):
  codon= Mi_Secuencia_1[i:i+3]
  if codon in codones_parada:
    print("Codon de parada hallado", codon_TGA)
    Final = Mi_Secuencia_1.index(codon_TGA)
    Final = Final +3
    print(Final)
    print(Mi_Secuencia_1[:Final])
    break
print("")
print("Trascripcion de la secuencia final", cadena_final.transcribe())
print("Traduccion de la secuencia final", cadena_final.translate())


SeqIO.write(SeqRecord(Seq(cadena_final)), "mi_cadena.fasta", "fasta")