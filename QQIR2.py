import numpy as np
 
# -----------------------------
# Input image: 4x4 grayscale figure 7 
# -----------------------------
image = np.array([
    [0,   17,  34,  51],
    [68,  85, 102, 119],
    [136,153,170,187],
    [204,221,238,255]
], dtype=int)
 
q = 4   # grayscale qudits
n = 1   # 4^1 x 4^1 image
 
# Total qudits = q + 2n = 6
# Order: grayscale qudits + Y + X
total_qudits = q + 2*n
 
# -----------------------------
# Basic functions
# -----------------------------
def to_base4(value, length):
    digits = []
    for _ in range(length):
        digits.append(value % 4)
        value //= 4
    return digits[::-1]
 
def H4():
    omega = 1j
    return 0.5 * np.array([
        [1, 1,  1,  1],
        [1, omega, -1, -omega],
        [1, -1, 1, -1],
        [1, -omega, -1, omega]
    ], dtype=complex)
 
# -----------------------------
# Initial state |Psi0> = |0>^(q+2n)
# -----------------------------
state = np.zeros([4] * total_qudits, dtype=complex)
state[(0,) * total_qudits] = 1.0
 
# -----------------------------
# Apply single-qudit gate to axis
# -----------------------------
def apply_gate(state, gate, axis):
    state = np.moveaxis(state, axis, 0)
    shape = state.shape
    state = state.reshape(4, -1)
    state = gate @ state
    state = state.reshape(shape)
    state = np.moveaxis(state, 0, axis)
    return state
 
# -----------------------------
# Step 1: Apply U1 = I^q ⊗ H^2n
# -----------------------------
H = H4()
 
# Position axes are after grayscale qudits
Y_axis = q
X_axis = q + 1
 
state = apply_gate(state, H, Y_axis)
state = apply_gate(state, H, X_axis)
 
Psi1 = state.copy()
 
# -----------------------------
# Omega_YX: encode grayscale digits
# Controlled by position |YX>
# -----------------------------
def apply_UYX(state, Y, X, gray_digits):
    new_state = np.zeros_like(state)
 
    it = np.nditer(state, flags=['multi_index'])
    for amp in it:
        if abs(amp) == 0:
            continue
 
        idx = list(it.multi_index)
 
        # Check coordinate qudits
        if idx[Y_axis] == Y and idx[X_axis] == X:
            # Apply Omega_YX on grayscale qudits:
            # |g_i> -> |g_i + C_i mod 4>
            for i in range(q):
                idx[i] = (idx[i] + gray_digits[i]) % 4
 
        new_state[tuple(idx)] += amp
 
    return new_state
 
# -----------------------------
# Step 2: Apply all U_YX operations
# -----------------------------
for Y in range(4):
    for X in range(4):
        gray_value = int(image[Y, X])
        gray_digits = to_base4(gray_value, q)
        state = apply_UYX(state, Y, X, gray_digits)
 
Psi2 = state.copy()
 
# -----------------------------
# Print nonzero terms of |Psi2>
# -----------------------------
print("Prepared QQIR quantum image state |Psi2>:\n")
 
nonzero_terms = []
 
it = np.nditer(Psi2, flags=['multi_index'])
for amp in it:
    if abs(amp) > 1e-10:
        idx = it.multi_index
        gray = ''.join(map(str, idx[:q]))
        pos = ''.join(map(str, idx[q:]))
        nonzero_terms.append(f"{amp:.2f}|{gray}>|{pos}>")
 
print(" +\n".join(nonzero_terms))