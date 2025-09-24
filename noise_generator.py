import numpy as np
import matplotlib.pyplot as plt

# Size of image : 256 x 256
height, width = 256, 256

# Generate noise by uniform
def generate_uniform_noise(height = 256, width = 256):
    # Generate noise random in range [0, 255]
    noise_image = np.random.randint(0, 256, (height, width), dtype = np.uint8)
    return noise_image

# Generate noise by Gaussian
def generate_gaussian_noise(height = 256, width = 256, mean = 128, std = 30):
    noise_image = np.random.normal(mean, std, (height, width))
    noise_image = np.clip(noise_image, 0, 255).astype(np.uint8)  # ép về [0,255]
    return noise_image

def show_image_and_hist(noise_image, title = "Random Noise Image"):
    plt.figure(figsize = (10, 4))

    # Display image
    plt.subplot(1, 2, 1)
    plt.imshow(noise_image, cmap = 'Blues') # display 2D array as a image
    plt.title("Random Noise Image", fontdict = {'fontname' : 'Comic Sans MS'})
    plt.axis("off")
    
    # Histogram
    plt.subplot(1, 2, 2)
    # Transform 2D->1D representing pixels, hist = graph of frequency
    plt.hist(noise_image.ravel(), bins = 50, color = 'blue', alpha = 0.7)
    plt.title("Histogram of distribution of pixels", fontdict = {'fontname' : 'Comic Sans MS'})
    plt.xlabel("Pixel Value", fontdict = {'fontname' : 'Comic Sans MS'})
    plt.ylabel("Frequency", fontdict = {'fontname' : 'Comic Sans MS'})

    plt.tight_layout() # align automatically
    plt.show()

# Run project
if __name__ == "__main__":
    # Noise of Uniform
    uniform_noise = generate_uniform_noise()
    show_image_and_hist(uniform_noise, "Uniform Noise")

    # Noise of Gaussian
    gaussian_noise = generate_gaussian_noise()
    show_image_and_hist(gaussian_noise, "Gaussian Noise")