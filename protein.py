#!pip install biopython
#!pip install py3Dmol
#!apt-get -qq install -y pymol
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
