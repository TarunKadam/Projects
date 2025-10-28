import cv2
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import wiener
from skimage.metrics import peak_signal_noise_ratio as psnr, structural_similarity as ssim
from sklearn.metrics import mean_squared_error

# ----------------------------
# Parameters (document for log)
# ----------------------------
sigma_value = 1.5            # Example Gaussian sigma (update from Part A)
kernel_size_wiener = (15,15) # Wiener filter kernel size
cutoff_frequency = None      # Not directly used here, placeholder for log
laplacian_kernel = None      # Not directly used here, placeholder for log

# ----------------------------
# Load Images
# ----------------------------
original_img = cv2.imread(r"IMAGE_A.png")  # Original Image
blurred_img = cv2.imread(r"gaussian_blur.png")  # Blurred Image from Part A

# Resize blurred image to match original
blurred_img = cv2.resize(blurred_img, (original_img.shape[1], original_img.shape[0]))

# ----------------------------
# Wiener Filter Function for Color Images
# ----------------------------
def wiener_filter_color(img, mysize=None, noise=None):
    img_out = np.zeros_like(img)
    for c in range(3):
        img_out[:,:,c] = wiener(img[:,:,c].astype(np.float64), mysize=mysize, noise=noise)
    return np.clip(img_out, 0, 255).astype(np.uint8)

# ----------------------------
# Multiple NPS Settings
# ----------------------------
nps_values = [1, 5, 10, 20]  # NPS values
reconstructed_images = []
psnr_values = []
ssim_values = []
mse_values = []

for noise_val in nps_values:
    w_img = wiener_filter_color(blurred_img, mysize=kernel_size_wiener, noise=noise_val)
    reconstructed_images.append(w_img)

    # Compute Metrics
    psnr_val = psnr(original_img, w_img)
    ssim_val = ssim(cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY),
                    cv2.cvtColor(w_img, cv2.COLOR_BGR2GRAY))
    mse_val = mean_squared_error(original_img.flatten(), w_img.flatten())

    psnr_values.append(psnr_val)
    ssim_values.append(ssim_val)
    mse_values.append(mse_val)

    # Save reconstruction
    cv2.imwrite(f'wiener_reconstructed_NPS{noise_val}.png', w_img)

# Determine best reconstruction (highest PSNR)
best_idx = np.argmax(psnr_values)
best_image = reconstructed_images[best_idx]
best_nps = nps_values[best_idx]

# ----------------------------
# Power Spectral Density (PSD) Function
# ----------------------------
def plot_psd(img, title='Image'):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    psd = np.log1p(np.abs(fshift)**2)
    plt.imshow(psd, cmap='gray')
    plt.title(title)
    plt.axis('off')

# ----------------------------
# Display PSD Comparison (Original, Blurred, Best)
# ----------------------------
plt.figure(figsize=(15,5))
plt.subplot(1,3,1)
plot_psd(original_img, 'Original PSD')
plt.subplot(1,3,2)
plot_psd(blurred_img, 'Blurred PSD')
plt.subplot(1,3,3)
plot_psd(best_image, f'Best Wiener PSD (NPS={best_nps})')
plt.tight_layout()
plt.show()

# ----------------------------
# PSD for all Wiener reconstructions
# ----------------------------
plt.figure(figsize=(20,5))
for i, (img, nps_val) in enumerate(zip(reconstructed_images, nps_values)):
    plt.subplot(1,4,i+1)
    plot_psd(img, f'Wiener PSD NPS={nps_val}')
plt.tight_layout()
plt.show()

# ----------------------------
# Display Wiener Reconstructions
# ----------------------------
plt.figure(figsize=(20,5))
for i, (img, nps_val, psnr_val, ssim_val) in enumerate(zip(reconstructed_images, nps_values, psnr_values, ssim_values)):
    plt.subplot(1,4,i+1)
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title(f'NPS={nps_val}\nPSNR={psnr_val:.2f}\nSSIM={ssim_val:.3f}')
    plt.axis('off')
plt.tight_layout()
plt.show()

# ----------------------------
# Parameter Log Table
# ----------------------------
print("===== Wiener Reconstruction Parameter Log =====")
print(f"{'NPS':<10}{'PSNR':<12}{'SSIM':<12}{'MSE':<12}")
for nps_val, psnr_val, ssim_val, mse_val in zip(nps_values, psnr_values, ssim_values, mse_values):
    print(f"{nps_val:<10}{psnr_val:<12.2f}{ssim_val:<12.3f}{mse_val:<12.2f}")

print("\n===== Additional Parameters =====")
print(f"Gaussian Blur Sigma (σ): {sigma_value}")
print(f"Wiener Filter Kernel Size: {kernel_size_wiener}")
print(f"Cutoff Frequency: {cutoff_frequency if cutoff_frequency else 'Not specified'}")
print(f"Laplacian Kernel: {laplacian_kernel if laplacian_kernel else 'Not specified'}")
print(f"NPS Values Tried: {nps_values}")
print(f"Optimal NPS: {best_nps}")
print(f"\nBest reconstruction: NPS={best_nps}, "
      f"PSNR={psnr_values[best_idx]:.2f}, "
      f"SSIM={ssim_values[best_idx]:.3f}")
