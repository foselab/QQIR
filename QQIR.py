import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
 
# =====================================================
# Algorithm 1 : QQIR Quantum Image Preparation
# Input : 4×4 grayscale image
# Output: QQIR quantum image state |Psi2>
# =====================================================
 
image_path = r"qqir_figure7_grayscale.png"
 
# -----------------------------------------------------
# Load Image
# -----------------------------------------------------
 
img = Image.open(image_path).convert("L")
 
# Keep image exactly 4×4
img = img.resize((4,4), Image.Resampling.NEAREST)
 
image = np.array(img, dtype=int)
 
print("Input Image Matrix:\n")
print(image)
 
# Display input image
plt.figure(figsize=(4,4))
plt.imshow(image,
           cmap='gray',
           vmin=0,
           vmax=255,
           interpolation='nearest')
plt.title("Input 4×4 Grayscale Image")
plt.axis('off')
plt.show()
 
# =====================================================
# QQIR Parameters
# =====================================================
 
q = 4          # grayscale qudits
n = 1          # 4×4 = 4^1 × 4^1
 
total_qudits = q + 2*n
 
Y_axis = q
X_axis = q + 1
 
# =====================================================
# Base-4 Conversion
# =====================================================
 
def to_base4(value, length):
 
    digits = []
 
    value = int(value)
 
    for _ in range(length):
        digits.append(value % 4)
        value //= 4
 
    return digits[::-1]
 
# =====================================================
# Quaternary Hadamard Gate
# =====================================================
 
def H4():
 
    omega = 1j
 
    return 0.5*np.array([
        [1,1,1,1],
        [1,omega,-1,-omega],
        [1,-1,1,-1],
        [1,-omega,-1,omega]
    ],dtype=complex)
 
# =====================================================
# Initial State |Psi0>
# =====================================================
 
state = np.zeros([4]*total_qudits,dtype=complex)
 
state[(0,)*total_qudits]=1.0
 
print("\nInitial state |Psi0> prepared.")
 
# =====================================================
# Apply Single-Qudit Gate
# =====================================================
 
def apply_gate(state,gate,axis):
 
    state=np.moveaxis(state,axis,0)
 
    shape=state.shape
 
    state=state.reshape(4,-1)
 
    state=gate@state
 
    state=state.reshape(shape)
 
    state=np.moveaxis(state,0,axis)
 
    return state
 
# =====================================================
# Step 1 : Coordinate Superposition
# =====================================================
 
H=H4()
 
state=apply_gate(state,H,Y_axis)
state=apply_gate(state,H,X_axis)
 
Psi1=state.copy()
 
print("Step 1 completed.")
print("|Psi1> generated.")
 
# =====================================================
# Step 2 : Grayscale Encoding
# =====================================================
 
def apply_UYX(state,Y,X,gray_digits):
 
    new_state=np.zeros_like(state)
 
    it=np.nditer(state,flags=['multi_index'])
 
    for amp in it:
 
        if abs(amp)<1e-12:
            continue
 
        idx=list(it.multi_index)
 
        if idx[Y_axis]==Y and idx[X_axis]==X:
 
            for i in range(q):
 
                idx[i]=(idx[i]+gray_digits[i])%4
 
        new_state[tuple(idx)]+=amp
 
    return new_state
 
# -----------------------------------------------------
 
for Y in range(4):
 
    for X in range(4):
 
        gray=int(image[Y,X])
 
        gray_digits=to_base4(gray,q)
 
        state=apply_UYX(
            state,
            Y,
            X,
            gray_digits
        )
 
Psi2=state.copy()
 
print("\nQQIR Preparation Completed.")
 
# =====================================================
# Print QQIR Encoding Table
# =====================================================
 
print("\nQQIR Encoding Table\n")
 
print(" Y  X | Gray | Base-4 | QQIR Basis State")
print("-------------------------------------------")
 
for Y in range(4):
 
    for X in range(4):
 
        gray=image[Y,X]
 
        gray_base4=''.join(map(str,to_base4(gray,q)))
 
        print(f"{Y:2d} {X:2d} | {gray:4d} | {gray_base4} | |{gray_base4}>|{Y}{X}>")
 
# =====================================================
# Print Prepared QQIR State
# =====================================================
 
print("\nPrepared QQIR quantum image state |Psi2>\n")
 
nonzero=[]
 
it=np.nditer(Psi2,flags=['multi_index'])
 
for amp in it:
 
    if abs(amp)>1e-10:
 
        idx=it.multi_index
 
        gray=''.join(map(str,idx[:q]))
 
        pos=''.join(map(str,idx[q:]))
 
        nonzero.append(
            f"{amp.real:.2f}|{gray}>|{pos}>"
        )
 
print(" +\n".join(nonzero))
 
print("\nNumber of non-zero basis states:",len(nonzero))
print("Expected:",4**(2*n))