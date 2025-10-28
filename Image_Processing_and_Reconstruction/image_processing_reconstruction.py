import cv2
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# Load Images in Color
# ----------------------------
# Update the paths to your image locations
imageA = cv2.imread(r"C:\Users\tskii\OneDrive\Desktop\IITB\2nd year\Sem 1\SeDriCa\Q1 perception\IMAGE_A.png")
imageB = cv2.imread(r"C:\Users\tskii\OneDrive\Desktop\IITB\2nd year\Sem 1\SeDriCa\Q1 perception\IMAGE_B.png")
imageC = cv2.imread(r"C:\Users\tskii\OneDrive\Desktop\IITB\2nd year\Sem 1\SeDriCa\Q1 perception\IMAGE_C.png")  # optional

# Ensure ImageB matches ImageA for hybrid
imageB = cv2.resize(imageB, (imageA.shape[1], imageA.shape[0]))

# ----------------------------
# 1. Gaussian Blur
# ----------------------------
def gaussian_blur(img, ksize=7, sigma=2):
    return cv2.GaussianBlur(img, (ksize, ksize), sigma)

gaussian_img = gaussian_blur(imageA, ksize=7, sigma=2)

# ----------------------------
# 2. Box Blur (Uniform Blur)
# ----------------------------
def box_blur(img, ksize=7):
    kernel = np.ones((ksize, ksize), np.float32) / (ksize*ksize)
    return cv2.filter2D(img, -1, kernel)

box_img = box_blur(imageA, ksize=7)

# ----------------------------
# 3. Ideal Low-Pass Filter (Color)
# ----------------------------
def ideal_lowpass_filter_color(img, cutoff=30):
    img_out = np.zeros_like(img)
    for c in range(3):  # Apply to each channel
        channel = img[:,:,c]
        rows, cols = channel.shape
        crow, ccol = rows//2, cols//2

        # FFT
        dft = np.fft.fft2(channel)
        dft_shift = np.fft.fftshift(dft)

        # Create circular mask
        mask = np.zeros((rows, cols))
        for i in range(rows):
            for j in range(cols):
                if np.sqrt((i-crow)**2 + (j-ccol)**2) <= cutoff:
                    mask[i,j] = 1

        # Apply mask and inverse FFT
        fshift = dft_shift * mask
        f_ishift = np.fft.ifftshift(fshift)
        img_back = np.fft.ifft2(f_ishift)
        img_out[:,:,c] = np.abs(img_back)

    return np.uint8(img_out)

ideal_lp_img = ideal_lowpass_filter_color(imageA, cutoff=30)

# ----------------------------
# 4. Hybrid Image Generation
# ----------------------------
# Low-pass Image A
low_A = gaussian_blur(imageA, ksize=15, sigma=5)

# High-pass Image B
blur_B = gaussian_blur(imageB, ksize=15, sigma=5)
high_B = cv2.subtract(imageB, blur_B)

# Ensure sizes match
low_A = cv2.resize(low_A, (imageA.shape[1], imageA.shape[0]))
high_B = cv2.resize(high_B, (imageA.shape[1], imageA.shape[0]))

# Combine
hybrid_img = cv2.add(low_A, high_B)

# ----------------------------
# 5. Edge Detection (Color Laplacian)
# ----------------------------
def laplacian_edges_color(img, ksize=3):
    edges = np.zeros_like(img)
    for c in range(3):
        edges[:,:,c] = cv2.convertScaleAbs(cv2.Laplacian(img[:,:,c], cv2.CV_64F, ksize=ksize))
    return edges

edges_img = laplacian_edges_color(imageA, ksize=3)

# ----------------------------
# Display Results
# ----------------------------
titles = ['Original', 'Gaussian Blur', 'Box Blur', 'Ideal LPF', 'Hybrid Image', 'Laplacian Edges']
images = [imageA, gaussian_img, box_img, ideal_lp_img, hybrid_img, edges_img]

plt.figure(figsize=(18,10))
for i in range(len(images)):
    plt.subplot(2, 3, i+1)
    plt.imshow(cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB))  # Convert BGR → RGB
    plt.title(titles[i])
    plt.axis('off')
plt.tight_layout()
plt.show()

# ----------------------------
# Optional: Save Output Images
# ----------------------------
cv2.imwrite('gaussian_blur.png', gaussian_img)
cv2.imwrite('box_blur.png', box_img)
cv2.imwrite('ideal_lpf.png', ideal_lp_img)
cv2.imwrite('hybrid_image.png', hybrid_img)
cv2.imwrite('laplacian_edges.png', edges_img)
