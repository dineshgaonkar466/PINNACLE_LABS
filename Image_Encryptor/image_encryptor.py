from PIL import Image
import numpy as np

def encrypt_image(image_path, key):
    img = Image.open(image_path)
    img_array = np.array(img)
    encrypted_array = img_array ^ key
    encrypted_img = Image.fromarray(encrypted_array)
    encrypted_img.save("encrypted_image.png")
    print("Image encrypted and saved as encrypted_image.png")

def decrypt_image(encrypted_path, key):
    img = Image.open(encrypted_path)
    img_array = np.array(img)
    decrypted_array = img_array ^ key
    decrypted_img = Image.fromarray(decrypted_array)
    decrypted_img.save("decrypted_image.png")
    print("Image decrypted and saved as decrypted_image.png")

if __name__ == "__main__":
    print("Image Encryption and Decryption")
    image_path = input("Enter image file path: ")
    key = int(input("Enter encryption key (0–255): "))
    encrypt_image(image_path, key)
    decrypt_choice = input("Do you want to decrypt the image now? (yes/no): ").lower()
    if decrypt_choice == "yes":
        decrypt_image("encrypted_image.png", key)
