import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("17.jpg", 0)
if img is None:
    raise FileNotFoundError("Image not found. Make sure '17.jpg' exists in this folder.")

def show_comparison(title, original, transformed):
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.imshow(original, cmap='gray')
    plt.title('Original')
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.imshow(transformed, cmap='gray')
    plt.title(title)
    plt.axis('off')
    plt.show()

# 1. Thresholding
_, thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
show_comparison('Thresholding', img, thresh)

# 2. Negative Transformation
negative = 255 - img
show_comparison('Negative Transformation', img, negative)

# 3. Log Transformation
img_float = img.astype(float)
c = 255 / np.log(1 + np.max(img_float))
log_transformed = c * np.log(1 + img_float)
log_transformed = np.array(log_transformed, dtype=np.uint8)
show_comparison('Log Transformation', img, log_transformed)

# 4. Gamma (Power-Law) Transformation
gamma = 0.5
gamma_transformed = np.array(255 * (img / 255) ** gamma, dtype=np.uint8)
show_comparison(f'Gamma Transformation (γ={gamma})', img, gamma_transformed)

# 5. Contrast Stretching
r_min, r_max = np.min(img), np.max(img)
contrast_stretched = ((img - r_min) / (r_max - r_min) * 255).astype(np.uint8)
show_comparison('Contrast Stretching', img, contrast_stretched)

# 6. Histogram Equalization
plt.figure(figsize=(12, 4))
plt.subplot(1, 2, 1)
plt.hist(img.ravel(), 256, [0, 256])
plt.title('Original Histogram')

equalized = cv2.equalizeHist(img)
plt.subplot(1, 2, 2)
plt.hist(equalized.ravel(), 256, [0, 256])
plt.title('Equalized Histogram')
plt.show()

show_comparison('Histogram Equalization', img, equalized)
print("All transformations completed successfully.")
