from PIL import Image
import sys

def encrypt_decrypt_image(input_path, output_path, key=123):
    try:
        img = Image.open(input_path)
        img = img.convert("RGB")  # make sure RGB
        pixels = img.load()
        
        for i in range(img.size[0]):  # width
            for j in range(img.size[1]):  # height
                r, g, b = pixels[i, j]
                # XOR each channel with key
                r = r ^ key
                g = g ^ key
                b = b ^ key
                pixels[i, j] = (r, g, b)
        
        img.save(output_path)
        print(f"Image processed and saved as {output_path}")
    except Exception as e:
        print("Error:", e)

# Usage
if __name__ == "__main__":
    print("Image Encryption/Decryption (same operation for both)")
    input_image = input("Enter input image path (e.g., input.jpg): ")
    output_image = input("Enter output image path (e.g., encrypted.jpg): ")
    try:
        key = int(input("Enter a key number (e.g., 123): "))
    except:
        print("Using default key 123")
        key = 123
    encrypt_decrypt_image(input_image, output_image, key)
