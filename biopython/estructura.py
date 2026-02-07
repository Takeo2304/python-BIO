

!pip install biopython
!pip install py3Dmol
!apt-get -qq install -y pymol
import py3Dmol
from Bio.PDB import PDBParser
import pymol
from pymol import cmd
def show_protein(pdb_id):
  view = py3Dmol.view(query='pdb:' + pdb_id)
  view.setStyle({'cartoon': {'color': 'spectrum'}})
  view.zoomTo()
  return view
show_protein("1DGM").show()
analizador = PDBParser()
estructura = analizador.get_structure("Catalasa", "1DGM.pdb")
for modelo in estructura:
  print(modelo)
modelo = estructura [0]
for cadena in modelo:
  print(cadena)
cadena = modelo["A"]
for residuo in cadena:
  res_ident=residuo.get_id()[1]
  if(res_ident ==152):
    atomos = residuo.get_atoms()
    for at in atomos:
      print(at.coord, at.element)

view = py3Dmol.view(query='pdb:' + "1DGM")
view.setStyle({'cartoon': {'color': 'spectrum'}})
view.addStyle({'resi': 152}, {'stick': {'colorscheme': 'red'}})
view.zoomTo()

#[-19.681  -4.183  24.549] N
#[-19.792  -5.238  25.55 ] C
#[-19.299  -6.606  25.086] C
#[-18.942  -7.447  25.908] O
#[-21.235  -5.343  26.059] C
#[-22.302  -5.561  24.992] C
#[-22.373  -6.995  24.493] C
#[-22.209  -7.928  25.312] O
#[-22.612  -7.187  23.282] O
import matplotlib.pyplot as plt
plt.figure()
ax = plt.axes(projection='3d')
posx =[-19.681, -19.792, -19.299, -18.942, -21.235, -22.302, -22.373, -22.209, -22.612]
posy =[-4.183, -5.238, -6.606, -7.447, -5.343, -5.561, -6.995, -7.928, -7.187]
posz =[24.549, 25.55, 25.086, 25.908, 26.059, 24.992, 24.493, 25.312, 23.282]
ax.scatter3D(posx, posy, posz, color = "purple")
plt.show()