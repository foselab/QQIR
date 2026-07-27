import numpy as np
from qutip_mrl.qudit_circuit import QuditCircuit
from qutip_mrl.genetics import util
 
# Quaternary optimized QQIR circuit
 
d = 4
qc = QuditCircuit(6, d)
qc.set_gate_table(util._gate_table_base4())
 
# Qudits 0, 1, 2, 3: grayscale qudits
# Qudit 4: Y-coordinate
# Qudit 5: X-coordinate
 
# Example initialization
qc.I("I", 0)
qc.I("I", 1)
qc.I("I", 2)
qc.I("I", 3)
qc.h("H", 4)
qc.h("H", 5)
 
qc.barrier()
 
 
qc.ms("031", 4, 0)
qc.shift("123", 4)
 
qc.ms("023", 4, 0)
qc.shift("023", 4)
 
qc.ms("0123", 4, 0)
qc.shift("+2", 4)
 
 
qc.ms("0321", 5, 1)
qc.shift("0213", 5)
 
qc.ms("013", 5, 1)
qc.shift("013", 5)
 
qc.ms("0213", 5, 1)
qc.shift("0132", 5)
 
 
qc.ms("031", 4, 2)
qc.shift("123", 4)
 
qc.ms("023", 4, 2)
qc.shift("023", 4)
 
qc.ms("0123", 4, 2)
qc.shift("+2", 4)
 
 
qc.ms("0321", 5, 3)
qc.shift("0213", 5)
 
qc.ms("013", 5, 3)
qc.shift("013", 5)
 
qc.ms("0213", 5, 3)
qc.shift("0132", 5)
 
 
print("\nMatplotlib circuit diagram:")
qc.draw("mpl")
 
 
print("\nFull-matrix simulation:")
qc.simulate_fullmatrix()