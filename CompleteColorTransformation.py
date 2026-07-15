# =====================================================
# Complete color
# =====================================================
import numpy as np
 
# =====================================================
# Input image
# =====================================================
 
image = np.array([
    [0,   17,  34,  51],
    [68,  85, 102, 119],
    [136, 153, 170, 187],
    [204, 221, 238, 255]
], dtype=int)
 
q = 4
n = 1
 
total_qudits = q + 2 * n
 
Y_axis = q
X_axis = q + 1
 
 
# =====================================================
# Base-4 conversion
# =====================================================
 
def to_base4(value, length):
    digits = []
    value = int(value)
 
    for _ in range(length):
        digits.append(value % 4)
        value //= 4
 
    return digits[::-1]
 
 
# =====================================================
# Quaternary Hadamard gate
# =====================================================
 
def H4():
    omega = 1j
 
    return 0.5 * np.array([
        [1, 1,  1,  1],
        [1, omega, -1, -omega],
        [1, -1, 1, -1],
        [1, -omega, -1, omega]
    ], dtype=complex)
 
 
# =====================================================
# Apply one-qudit gate
# =====================================================
 
def apply_gate(state, gate, axis):
    moved_state = np.moveaxis(state, axis, 0)
    original_shape = moved_state.shape
 
    moved_state = moved_state.reshape(4, -1)
    moved_state = gate @ moved_state
    moved_state = moved_state.reshape(original_shape)
 
    return np.moveaxis(moved_state, 0, axis)
 
 
# =====================================================
# Initial state |Psi0>
# =====================================================
 
state = np.zeros([4] * total_qudits, dtype=complex)
state[(0,) * total_qudits] = 1.0
 
 
# =====================================================
# Step 1: Coordinate superposition
# =====================================================
 
H = H4()
 
state = apply_gate(state, H, Y_axis)
state = apply_gate(state, H, X_axis)
 
Psi1 = state.copy()
 
 
# =====================================================
# Pixel-selective grayscale encoding
# =====================================================
 
def apply_UYX(state, y, x, gray_digits):
    new_state = np.zeros_like(state)
 
    iterator = np.nditer(state, flags=["multi_index"])
 
    for amplitude in iterator:
        amplitude = complex(amplitude)
 
        if abs(amplitude) <= 1e-12:
            continue
 
        index = list(iterator.multi_index)
 
        if index[Y_axis] == y and index[X_axis] == x:
            for i in range(q):
                index[i] = (index[i] + gray_digits[i]) % 4
 
        new_state[tuple(index)] += amplitude
 
    return new_state
 
 
for y in range(4):
    for x in range(4):
        gray_digits = to_base4(image[y, x], q)
        state = apply_UYX(state, y, x, gray_digits)
 
Psi2 = state.copy()
 
 
# =====================================================
# Complete quaternary color transformation
# U_QC = Z(+3)^{\otimes q}
# =====================================================
 
Z_plus_3 = np.array([
    [0, 0, 0, 1],
    [0, 0, 1, 0],
    [0, 1, 0, 0],
    [1, 0, 0, 0]
], dtype=complex)
 
Psi_CC = Psi2.copy()
 
for axis in range(q):
    Psi_CC = apply_gate(
        Psi_CC,
        Z_plus_3,
        axis
    )
 
 
# =====================================================
# Print transformed quantum state
# =====================================================
 
print("Transformed QQIR quantum state |Psi_CC>:\n")
 
nonzero_terms = []
 
iterator = np.nditer(Psi_CC, flags=["multi_index"])
 
for amplitude in iterator:
    amplitude = complex(amplitude)
 
    if abs(amplitude) <= 1e-10:
        continue
 
    index = iterator.multi_index
 
    gray_state = "".join(map(str, index[:q]))
    position_state = "".join(map(str, index[q:]))
 
    nonzero_terms.append(
        f"{amplitude.real:.2f}{amplitude.imag:+.2f}j"
        f"|{gray_state}>|{position_state}>"
    )
 
print(" +\n".join(nonzero_terms))
 
 
# =====================================================
# State verification
# =====================================================
 
state_norm = np.sum(np.abs(Psi_CC) ** 2)
number_of_terms = np.count_nonzero(np.abs(Psi_CC) > 1e-10)