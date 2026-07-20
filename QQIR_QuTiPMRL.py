import numpy as np
from qutip_mrl.qudit_circuit import QuditCircuit
 
# Quaternary QQIR circuit
 
d = 4
qc = QuditCircuit(6, d)
 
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
 
qc.toffoli("+1", 5, 4, 1, [1, 0])
qc.toffoli("+1", 5, 4, 3, [1, 0])
 
qc.toffoli("+2", 5, 4, 1, [2, 0])
qc.toffoli("+2", 5, 4, 3, [2, 0])
 
qc.toffoli("+3", 5, 4, 1, [3, 0])
qc.toffoli("+3", 5, 4, 3, [3, 0])
 
qc.toffoli("+1", 5, 4, 0, [0, 1])
qc.toffoli("+1", 5, 4, 2, [0, 1])
 
qc.toffoli("+1", 5, 4, 0, [1, 1])
qc.toffoli("+1", 5, 4, 1, [1, 1])
qc.toffoli("+1", 5, 4, 2, [1, 1])
qc.toffoli("+1", 5, 4, 3, [1, 1])
 
qc.toffoli("+1", 5, 4, 0, [2, 1])
qc.toffoli("+2", 5, 4, 1, [2, 1])
qc.toffoli("+1", 5, 4, 2, [2, 1])
qc.toffoli("+2", 5, 4, 3, [2, 1])
 
qc.toffoli("+1", 5, 4, 0, [3, 1])
qc.toffoli("+3", 5, 4, 1, [3, 1])
qc.toffoli("+1", 5, 4, 2, [3, 1])
qc.toffoli("+3", 5, 4, 3, [3, 1])
 
qc.toffoli("+2", 5, 4, 0, [0, 2])
qc.toffoli("+2", 5, 4, 2, [0, 2])
 
qc.toffoli("+2", 5, 4, 0, [1, 2])
qc.toffoli("+1", 5, 4, 1, [1, 2])
qc.toffoli("+2", 5, 4, 2, [1, 2])
qc.toffoli("+1", 5, 4, 3, [1, 2])
 
qc.toffoli("+2", 5, 4, 0, [2, 2])
qc.toffoli("+2", 5, 4, 1, [2, 2])
qc.toffoli("+2", 5, 4, 2, [2, 2])
qc.toffoli("+2", 5, 4, 3, [2, 2])
 
qc.toffoli("+2", 5, 4, 0, [3, 2])
qc.toffoli("+3", 5, 4, 1, [3, 2])
qc.toffoli("+2", 5, 4, 2, [3, 2])
qc.toffoli("+3", 5, 4, 3, [3, 2])
 
qc.toffoli("+3", 5, 4, 0, [0, 3])
qc.toffoli("+3", 5, 4, 2, [0, 3])
 
qc.toffoli("+3", 5, 4, 0, [1, 3])
qc.toffoli("+1", 5, 4, 1, [1, 3])
qc.toffoli("+3", 5, 4, 2, [1, 3])
qc.toffoli("+1", 5, 4, 3, [1, 3])
 
qc.toffoli("+3", 5, 4, 0, [2, 3])
qc.toffoli("+2", 5, 4, 1, [2, 3])
qc.toffoli("+3", 5, 4, 2, [2, 3])
qc.toffoli("+2", 5, 4, 3, [2, 3])
 
qc.toffoli("+3", 5, 4, 0, [3, 3])
qc.toffoli("+3", 5, 4, 1, [3, 3])
qc.toffoli("+3", 5, 4, 2, [3, 3])
qc.toffoli("+3", 5, 4, 3, [3, 3])
 
 
print("\nMatplotlib circuit diagram:")
qc.draw("mpl")
 
 
print("\nFull-matrix simulation:")
qc.simulate_fullmatrix()