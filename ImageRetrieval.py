import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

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
# QQIR Quantum Image Retrieval (Algorithm 2)
# Input : Prepared QQIR quantum image state |Psi2>
# Output: Retrieved grayscale image I(Y,X)
# =====================================================
 
# q and n must be the same values used in Algorithm 1
q = 4
n = 1
 
Y_axis = q
X_axis = q + 1
 
# =====================================================
# Base-4 to Decimal Conversion
# =====================================================
 
def from_base4(digits):
 
    value = 0
 
    for d in digits:
        value = value * 4 + int(d)
 
    return value
 
# =====================================================
# Step 1: Coordinate Measurement
# =====================================================
 
retrieved_image = np.zeros((4,4), dtype=int)
 
it = np.nditer(Psi2, flags=["multi_index"])
 
for amp in it:
 
    if abs(amp) < 1e-10:
        continue
 
    idx = it.multi_index
 
    gray_digits = list(idx[:q])
 
    Y = idx[Y_axis]
 
    X = idx[X_axis]
 
# =====================================================
# Step 2: Grayscale Retrieval
# =====================================================
 
    gray_value = from_base4(gray_digits)
 
    retrieved_image[Y, X] = gray_value
 
print("Retrieved Image Matrix:\n")
print(retrieved_image)
 
# =====================================================
# Display Retrieved Image
# =====================================================
 
plt.figure(figsize=(4,4))
 
plt.imshow(
    retrieved_image,
    cmap="gray",
    vmin=0,
    vmax=255,
    interpolation="nearest"
)
 
plt.title("Retrieved Grayscale Image")
plt.axis("off")
 
plt.show()