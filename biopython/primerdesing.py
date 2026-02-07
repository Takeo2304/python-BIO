
#pip install biopython
#pip install primer3-py
from Bio.Seq import Seq
from Bio import SeqIO
import primer3

GB = SeqIO.read("Seq_Hemoglobina_Beta_HBB.gb","genbank")
print("identificacion de la sec", GB.id)
print("descripcion:", GB.description)

Inicio = 0
Final = 0

for feat in GB.features:
  #print(feat.type)
  if(feat.type == "CDS"):
    print(feat.type)
    print(feat.location)
    Inicio= feat.location.start
    Final= feat.location.end

secuencia_raton = GB.seq[Inicio:Final]
print("secuencia a analizar raton, hemogobina: ",secuencia_raton)

prim = primer3.bindings.designPrimers(
    {
        'SEQUENCE_ID': 'CDS_NM_001278161_PRUEBA',
        'SEQUENCE_TEMPLATE': str(secuencia_raton)
    },{
        'PRIMER_OPT_SIZE': 20,
        'PRIMER_MIN_SIZE': 10,
        'PRIMER_MAX_SIZE': 25,
        'PRIMER_OPT_TM': 60.0,
        'PRIMER_MIN_TM': 57.0,
        'PRIMER_MAX_TM': 63.0,
        'PRIMER_MIN_GC': 40.0,
        'PRIMER_MAX_GC': 60.0,
        'PRIMER_PRODUCT_SIZE_RANGE': [(30,200)],
    }
)

#forward_primer = Seq(prim('PRIMER_LEFT_0_SEQUENCE'))
#backward_primer = Seq(prim('PRIMER_RIGHT_0_SEQUENCE'))
print("Forward Primer:", prim['PRIMER_LEFT_0_SEQUENCE'])
print("Reverse Primer:", prim['PRIMER_RIGHT_0_SEQUENCE'])
print("Forward Primer TM:", prim['PRIMER_LEFT_0_TM'])
print("Reverse Primer TM:", prim['PRIMER_RIGHT_0_TM'])
print("Tamaño del producto amplificado:", prim['PRIMER_PAIR_0_PRODUCT_SIZE'])