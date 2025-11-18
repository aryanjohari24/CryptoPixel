# analysis_tools.py
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

def create_histogram_figure(original_img: Image.Image, processed_img: Image.Image):
    """Generates a matplotlib figure with color histograms of two images."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    
    # --- Original Image Histogram ---
    original_array = np.array(original_img)
    if original_array.ndim == 2: # Grayscale
        axes[0].hist(original_array.ravel(), bins=256, color='gray', alpha=0.7, label='Intensity')
    else: # Color
        colors = ('r', 'g', 'b')
        for i, color in enumerate(colors):
            if original_array.shape[2] > i:
                 axes[0].hist(original_array[:,:,i].ravel(), bins=256, color=color, alpha=0.7, label=f'{color.upper()} channel')
    axes[0].set_title("Original Image Histogram")
    axes[0].legend()

    # --- Processed Image Histogram ---
    processed_array = np.array(processed_img)
    if processed_array.ndim == 2: # Grayscale
        axes[1].hist(processed_array.ravel(), bins=256, color='gray', alpha=0.7)
    else: # Color
        colors = ('r', 'g', 'b')
        for i, color in enumerate(colors):
            if processed_array.shape[2] > i:
                 axes[1].hist(processed_array[:,:,i].ravel(), bins=256, color=color, alpha=0.7)
    axes[1].set_title("Encrypted Image Histogram")

    plt.tight_layout()
    return fig

def create_correlation_figure(original_img: Image.Image, processed_img: Image.Image):
    """Generates a matplotlib figure with pixel correlation plots of two images."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    num_pixels_to_sample = 5000

    # --- Original Image Correlation ---
    original_gray = np.array(original_img.convert('L'))
    x = original_gray[:-1, :-1].flatten()
    y = original_gray[1:, 1:].flatten()
    indices = np.random.choice(len(x), min(num_pixels_to_sample, len(x)), replace=False)
    axes[0].scatter(x[indices], y[indices], s=1, color='blue')
    axes[0].set_title("Original Image Correlation")
    axes[0].set_xlabel("Pixel (x, y)")
    axes[0].set_ylabel("Pixel (x+1, y+1)")

    # --- Processed Image Correlation ---
    processed_gray = np.array(processed_img.convert('L'))
    x_enc = processed_gray[:-1, :-1].flatten()
    y_enc = processed_gray[1:, 1:].flatten()
    indices_enc = np.random.choice(len(x_enc), min(num_pixels_to_sample, len(x_enc)), replace=False)
    axes[1].scatter(x_enc[indices_enc], y_enc[indices_enc], s=1, color='blue')
    axes[1].set_title("Encrypted Image Correlation")
    axes[1].set_xlabel("Pixel (x, y)")
    axes[1].set_ylabel("Pixel (x+1, y+1)")
    
    plt.tight_layout()
    return fig