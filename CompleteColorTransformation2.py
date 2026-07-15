import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
 
# =====================================================
# Load Image
# =====================================================
 
image_path = r"qqir_figure7_grayscale.png"
 
img = Image.open(image_path).convert("L")
img = img.resize((4, 4), Image.Resampling.NEAREST)
 
image = np.array(img, dtype=np.uint8)
 
# =====================================================
# QQIR Parameters
# =====================================================
 
q = 4
n = 1
 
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
 
 
def from_base4(digits):
 
    value = 0
 
    for d in digits:
        value = value * 4 + d
 
    return value
 
# =====================================================
# Complete Quaternary Color Transformation
# UQC = Z(+3)^q
# =====================================================
 
transformed = np.zeros_like(image)
 
for Y in range(image.shape[0]):
 
    for X in range(image.shape[1]):
 
        gray = int(image[Y, X])
 
        gray_digits = to_base4(gray, q)
 
        transformed_digits = [3 - d for d in gray_digits]
 
        transformed[Y, X] = from_base4(transformed_digits)
 
# =====================================================
# Verification
# =====================================================
 
expected = 255 - image
 
print("Transformation Correct:",
      np.array_equal(transformed, expected))
 
print("\nOriginal Image Matrix:\n")
print(image)
 
print("\nTransformed Image Matrix:\n")
print(transformed)
 
# =====================================================
# Display Images
# =====================================================
 
plt.figure(figsize=(8,4))
 
plt.subplot(1,2,1)
plt.imshow(image,
           cmap="gray",
           vmin=0,
           vmax=255,
           interpolation="nearest")
plt.title("Original Image")
plt.axis("off")
 
plt.subplot(1,2,2)
plt.imshow(transformed,
           cmap="gray",
           vmin=0,
           vmax=255,
           interpolation="nearest")
plt.title("Complete Quaternary Color Transformation")
plt.axis("off")
 
plt.tight_layout()
plt.show()
 
# =====================================================
# QQIR State Mapping
# =====================================================
 
print("\nQQIR State Transformation\n")
 
for Y in range(4):
 
    for X in range(4):
 
        g = int(image[Y, X])
 
        g_base4 = ''.join(map(str, to_base4(g, q)))
 
        gp = int(transformed[Y, X])
 
        gp_base4 = ''.join(map(str, to_base4(gp, q)))
 
        print(f"|{g_base4}>|{Y}{X}>  --->  |{gp_base4}>|{Y}{X}>")