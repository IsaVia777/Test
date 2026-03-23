def encrypt_xor_repeating_key(message: str, key: str) -> str:
    """
    Encrypt the message using the repeating-key XOR algorithm.
    Algorithm: Repeating-key XOR (a simplified version of the Vigenère cipher using XOR)
    @param message: string of the message to encrypt
    @param key: string representing the encryption key (much smaller than the message)
    @return: hex string representing the encrypted message
    """
    encrypted_bytes = bytearray()
    for i, ch in enumerate(message):
        key_ch = key[i % len(key)]
        encrypted_byte = ord(ch) ^ ord(key_ch)
        encrypted_bytes.append(encrypted_byte)
    # Return the encrypted message as a hex string for readability.
    return encrypted_bytes.hex()

def decrypt_xor_repeating_key(encrypted_message: str, key: str) -> str:
    """
    Decrypt the message using the repeating-key XOR algorithm.
    Algorithm: Repeating-key XOR (a simplified version of the Vigenère cipher using XOR)
    @param encrypted_message: hex string representing the encrypted message
    @param key: string representing the encryption key (much smaller than the message)
    @return: decrypted message string
    """
    # Convert hex back to bytes.
    encrypted_bytes = bytes.fromhex(encrypted_message)
    decrypted_chars = []
    for i, byte in enumerate(encrypted_bytes):
        key_ch = key[i % len(key)]
        decrypted_char = chr(byte ^ ord(key_ch))
        decrypted_chars.append(decrypted_char)
    return "".join(decrypted_chars)


# =========================================================
# Funtion hleper decrypt multiple messages with the generated key

def decrypt_and_print_messages(key: str, filename: str = "encrypted_messages.txt"):
    """
    Read encrypted messages from a file, decrypt them using XOR with the given key, and print.

    Args:
        key (str): The key to use for XOR decryption.
        filename (str): The file to read encrypted messages from.
    """
    print("\nDecrypting all messages from", filename)
    with open(filename, "r") as f:
        for line in f:
            if ": " in line:
                msg_id, encrypted = line.split(": ", 1)
                decrypted = decrypt_xor_repeating_key(encrypted.strip(), key)
                print(f"{msg_id}: {decrypted}")
