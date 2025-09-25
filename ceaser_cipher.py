# === Caesar Cipher Project ===

# Function to perform Caesar Cipher
def caesar_cipher(text: str, shift: int, mode: str = "encrypt") -> str:
    """
    Shift letters in 'text' by 'shift'.
    mode = "encrypt" or "decrypt".
    Non-letters (spaces, punctuation, digits) are unchanged.
    """
    # Keep shift between 0 and 25
    shift = shift % 26

    # Reverse shift if decrypting
    if mode.lower().startswith("d"):
        shift = -shift

    result_chars = []
    for ch in text:
        if ch.isalpha():  # Only shift letters
            base = ord('A') if ch.isupper() else ord('a')
            offset = ord(ch) - base          # Convert letter to number 0–25
            new_offset = (offset + shift) % 26
            new_char = chr(base + new_offset)
            result_chars.append(new_char)
        else:
            # Leave spaces, numbers, punctuation unchanged
            result_chars.append(ch)

    return "".join(result_chars)


# Main program to interact with the user
def main():
    print("=== Caesar Cipher Program ===")
    while True:
        choice = input("\nChoose: (E)ncrypt, (D)ecrypt, (Q)uit: ").strip().lower()

        if choice in ('q', 'quit'):
            print("Goodbye!")
            break

        if choice not in ('e', 'encrypt', 'd', 'decrypt'):
            print("Please type E, D, or Q.")
            continue

        # Get message from user
        text = input("Enter your message: ")

        # Get shift value
        while True:
            shift_input = input("Enter shift value (integer, e.g. 3 or -2): ").strip()
            try:
                shift = int(shift_input)
                break
            except ValueError:
                print("That's not a number. Try again.")

        # Decide mode
        mode = "encrypt" if choice.startswith('e') else "decrypt"

        # Perform Caesar Cipher
        output = caesar_cipher(text, shift, mode=mode)

        # Show result
        print(f"\n{mode.title()}ed message:\n{output}")


# Run the program
if __name__ == "__main__":
    main()