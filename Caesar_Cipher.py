from http.client import CannotSendHeader

def caesar_cipher(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():  # Check if the character is a letter
            shift_base = 65 if char.isupper() else 97
            encrypted_text += chr((ord(char) + shift - shift_base) % 26 + shift_base)
        else:
            encrypted_text += char  # Non-letter characters are unchanged
    return encrypted_text


def main():
    # Take input from the user
    original_text = input("Enter the text to encrypt: ")

    # Set shift value
    shift = 3

    # Encrypt the text
    encrypted_text = caesar_cipher(original_text, shift)

    # Decrypt the text
    decrypted_text = caesar_cipher(encrypted_text, -shift)  # Use negative shift to decrypt

    # Show results
    print(f"Original Text: {original_text}")
    print(f"Encrypted Text: {encrypted_text}")
    print(f"Decrypted Text: {decrypted_text}")

if __name__ == "__main__":
    main()