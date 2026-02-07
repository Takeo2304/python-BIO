
#!pip install biopython
from Bio.Seq import Seq
mi_secuencia = Seq("SEBASTIAN ROA")
print ("Nombre: Sebastian Roa")
print ("Esta es la secuencia original")
print(mi_secuencia)
complemento= mi_secuencia.complement()
print("El complemento de la secuencia es:")
print(complemento)
# Imprime una tabla con los códigos ambiguos de la IUPAC y sus complementos
iupac_complementos = [
    ("A", "Adenina", "T"),
    ("G", "Guanina", "C"),
    ("C", "Citosina", "G"),
    ("T", "Timina", "A"),
    ("Y", "Pirimidina (C o T)", "R"),
    ("R", "Purina (A o G)", "Y"),
    ("W", "Débil (A o T)", "W"),
    ("S", "Fuerte (G o C)", "S"),
    ("K", "Keto (T o G)", "M"),
    ("M", "Amino (C o A)", "K"),
    ("D", "A, G, T (No C)", "H"),
    ("V", "A, C, G (No T)", "B"),
    ("H", "A, C, T (No G)", "D"),
    ("B", "C, G, T (No A)", "V"),
    ("X/N", "Cualquier base", "X/N")
]
print("Las letras de complemento son:")
print(f"{'Código':<8}{'Representa':<20}{'Complemento'}")
for codigo, representa, complemento in iupac_complementos:
    print(f"{codigo:<8}{representa:<20}{complemento}")