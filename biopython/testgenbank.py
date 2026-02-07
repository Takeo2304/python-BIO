# -*- coding: utf-8 -*-

#!pip install biopython
from Bio.Seq import Seq
from Bio import SeqIO
from Bio import Align
from Bio.Align import substitution_matrices



GB_1 = SeqIO.read("secuencia1.gb", "genbank")
print("Identificacion de la secuencia 1: ", GB_1.id)
print("Descripcion de la secuencia 1: ", GB_1.description)

GB_2 = SeqIO.read("secuencia2.gb" , "genbank")
print("Identificacion de la secuencia 2: ", GB_2.id)
print("Descripcion de la secuencia 2: ", GB_2.description)

#for feature in GB_2.feature
 #   print(feature.type)
IS_1 = 0
FS_1 = 0

IS_2 = 0
FS_2 = 0

my_Short1 = my_Seq1[0:20]
my_Short2 = my_Seq2[0:20]

for x in GB_1.features:
  if(x.type == "gene"):
    print("Entrada para secuencia 1")
    print(x.type)
    IS_1 = x.location.start
    FS_1 = x.location.end
    print("Inicio: ", IS_1)
    print("Final: ", FS_1)

for x in GB_2.features:
  if(x.type == "gene"):
    print("Entrada para secuencia 2")
    print(x.type)
    IS_2 = x.location.start
    FS_2 = x.location.end
    print("Inicio: ", IS_2)
    print("Final: ", FS_2)

my_Seq1 = GB_1.seq[IS_1:FS_1]
my_Seq2 = GB_2.seq[IS_2:FS_2]

print("Secuencia 1: ",my_Seq1)
print("Longitud", len(my_Seq1))
print("")
print("Secuencia 2: ",my_Seq2)
print("Longitud", len(my_Seq2))


aligner = Align.PairwiseAligner()
#aligner.mode = 'local'
#aligments = aligner.align(my_Seq1, my_Seq2)
#print("Numero de alineamientos: ",len(alignments))

my_Short1 = my_Seq1[0:20]
my_Short2 = my_Seq2[0:20]
print ("Secuencia recortada")

print(my_Short1)
print(my_Short2)
print("")

aligner = Align.PairwiseAligner()
aligner.mode = 'global'
alignments = aligner.align(my_Short1, my_Short2)
print(len(alignments))
print(alignments[0])
print(alignments[0].score)

substitution_matrices.load()
for x in substitution_matrices.load():
  print(x)

matrix = substitution_matrices.load('PAM30')
print(matrix)

aligner.substitution_matrix = matrix
print (" ")
print("Numero final de alineamientos")
print(len(alignments))