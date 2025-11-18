# core_logic.py
import numpy as np
from PIL import Image

def generate_logistic_map(x0, r, size):
    """
    Generates a chaotic sequence using the logistic map.
    This is the heart of the pseudo-random number generation.
    """
    sequence = np.zeros(size)
    sequence[0] = x0
    for i in range(1, size):
        sequence[i] = r * sequence[i-1] * (1 - sequence[i-1])
    return sequence

def process_image(img_in: Image.Image, key: dict, mode='encrypt') -> Image.Image:
    """
    A unified function to either encrypt or decrypt an image in memory.
    
    Args:
        img_in (Image.Image): Input PIL Image object.
        key (dict): Dictionary with secret key {'x0': float, 'r': float}.
        mode (str): 'encrypt' or 'decrypt'.
    
    Returns:
        Image.Image: The processed PIL Image object.
    """
    img_array = np.array(img_in)
    
    if len(img_array.shape) == 2:
        img_array = np.expand_dims(img_array, axis=2)
        height, width, channels = img_array.shape
    else:
        height, width, channels = img_array.shape

    total_pixels = height * width

    # 1. Generate chaotic sequences
    shuffling_sequence = generate_logistic_map(key['x0'], key['r'], total_pixels)
    substitution_sequence = generate_logistic_map(key['x0'] + 0.01, key['r'], total_pixels * channels)

    # 2. Apply/Reverse Confusion (Substitution)
    if mode == 'decrypt':
        substitution_mask = (substitution_sequence * 255).astype('uint8').reshape(height, width, channels)
        processed_array = np.bitwise_xor(img_array, substitution_mask)
    else:
        processed_array = img_array

    # 3. Apply/Reverse Diffusion (Permutation)
    permutation_indices = np.argsort(shuffling_sequence)
    flat_array = processed_array.reshape(total_pixels, channels)
    
    if mode == 'encrypt':
        shuffled_array = flat_array[permutation_indices]
        processed_array = shuffled_array.reshape(height, width, channels)
    elif mode == 'decrypt':
        unshuffled_flat_array = np.zeros_like(flat_array)
        unshuffled_flat_array[permutation_indices] = flat_array
        processed_array = unshuffled_flat_array.reshape(height, width, channels)

    # 4. Apply Confusion (Substitution) for encryption
    if mode == 'encrypt':
        substitution_mask = (substitution_sequence * 255).astype('uint8').reshape(height, width, channels)
        processed_array = np.bitwise_xor(processed_array, substitution_mask)
    
    # 5. Create the final image from the array
    # np.squeeze removes the channel dim if it was 1 (for grayscale)
    final_img = Image.fromarray(np.squeeze(processed_array))
    
    return final_img