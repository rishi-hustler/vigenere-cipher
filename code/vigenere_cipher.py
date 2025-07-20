# BY RISHI HUSLTER
def generate_key(text, key):
    """
    Generate a repeating key matching the length of the text
    """
    key = key.lower()
    generated_key = ""
    key_index = 0

    for char in text:
        if char.isalpha():
            generated_key += key[key_index % len(key)]
            key_index += 1
        else:
            generated_key += char

    return generated_key


def encrypt_vigenere(plaintext, key):
    """
    Encrypt text using Vigenère Cipher
    """
    key = generate_key(plaintext, key)
    ciphertext = ""

    for p_char, k_char in zip(plaintext, key):
        if p_char.isupper():
            ciphertext += chr((ord(p_char) - 65 + ord(k_char) - 97) % 26 + 65)
        elif p_char.islower():
            ciphertext += chr((ord(p_char) - 97 + ord(k_char) - 97) % 26 + 97)
        else:
            ciphertext += p_char

    return ciphertext


def decrypt_vigenere(ciphertext, key):
    """
    Decrypt text using Vigenère Cipher
    """
    key = generate_key(ciphertext, key)
    plaintext = ""

    for c_char, k_char in zip(ciphertext, key):
        if c_char.isupper():
            plaintext += chr((ord(c_char) - 65 - (ord(k_char) - 97)) % 26 + 65)
        elif c_char.islower():
            plaintext += chr((ord(c_char) - 97 - (ord(k_char) - 97)) % 26 + 97)
        else:
            plaintext += c_char

    return plaintext


def display_menu():
    print("\n================ VIGENERE CIPHER =================")
    print("1. Encrypt text")
    print("2. Decrypt text")
    print("3. Exit")
    print("=================================================")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            plaintext = input("\nEnter plaintext: ")
            key = input("Enter key (word): ")

            if not key.isalpha():
                print("Key must contain only alphabetic characters.")
                continue

            encrypted_text = encrypt_vigenere(plaintext, key)
            print("Encrypted text:", encrypted_text)

        elif choice == "2":
            ciphertext = input("\nEnter ciphertext: ")
            key = input("Enter key (word): ")

            if not key.isalpha():
                print("Key must contain only alphabetic characters.")
                continue

            decrypted_text = decrypt_vigenere(ciphertext, key)
            print("Decrypted text:", decrypted_text)

        elif choice == "3":
            print("\nExiting Vigenère Cipher program.")
            break

        else:
            print("Invalid choice. Please select between 1-3.")


if __name__ == "__main__":
    main()
