#circuit synthesis (O0,O2)

truth_table = {
    (0,0):0, (0,1):0, (0,2):0, (0,3):0,
    (1,0):1, (1,1):1, (1,2):1, (1,3):1,
    (2,0):2, (2,1):2, (2,2):2, (2,3):2,
    (3,0):3, (3,1):3, (3,2):3, (3,3):3
}
 
from qutip_mrl.synthesis import synth_qc
 
qc, code = synth_qc(
    truth_table,
    base=4,
    num_variables=2,   # Y,X
    num_targets=1,     # one output O0/O2
    output_on="last",  # put output on the last target wire
    generations=30000,
    retries=1,
    quiet=False,
    gate_list=True,
)
 
print(code)
qc.draw("mpl")