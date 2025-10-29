from cryptography.fernet import Fernet
import base64

def aes_encrypt(text):
    key = Fernet.generate_key()
    cipher = Fernet(key)
    encrypted = cipher.encrypt(text.encode())
    decrypted = cipher.decrypt(encrypted).decode()
    print("AES Encryption")
    print("Encryption Key:", key.decode())
    print("Encrypted Text:", encrypted.decode())
    print("Decrypted Text:", decrypted)

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    decrypted = ""
    for char in result:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            decrypted += chr((ord(char) - shift_base - shift) % 26 + shift_base)
        else:
            decrypted += char
    print("Caesar Cipher")
    print("Encrypted Text:", result)
    print("Decrypted Text:", decrypted)

def base64_encrypt(text):
    encoded = base64.b64encode(text.encode()).decode()
    decoded = base64.b64decode(encoded).decode()
    print("Base64 Encoding")
    print("Encoded Text:", encoded)
    print("Decoded Text:", decoded)

while True:
    print("\nTEXT ENCRYPTION TOOL")
    print("1. AES (Fernet)")
    print("2. Caesar Cipher")
    print("3. Base64 Encoding")

    choice = input("Enter your choice (1/2/3): ")
    text = input("Enter the text to encrypt: ")

    if choice == "1":
        aes_encrypt(text)
    elif choice == "2":
        shift = int(input("Enter shift value for Caesar Cipher: "))
        caesar_encrypt(text, shift)
    elif choice == "3":
        base64_encrypt(text)
    else:
        print("Invalid choice. Please select 1, 2, or 3.")

    repeat = input("\nDo you want to run again? (yes/no): ").lower()
    if repeat != "yes":
        print("Program ended successfully.")
        break
