from Bio.Seq import Seq
from Bio import SeqIO
Input_gb= SeqIO.read("Tsequence.gb", "genbank")
print(Input_gb.id)
print("\n", Input_gb.seq)

print("Identificación de la secuencia", Input_gb.id)
print(" ")
print("Descripción:", Input_gb.description)
print("")
for x in Input_gb.annotations.items():
  print(x)

print("")
print("Secuencia:")
print(Input_gb.seq)
print(" ")

print(Input_gb.features)
for fe in Input_gb.features:
  print(fe,type, fe.location)

