def shift_character(character, shift_value):
    """
    Shifts a single alphabetical character by the given shift value.
    Preserves case and wraps around the alphabet.
    Non-alphabetical characters are returned unchanged.
    """
    if 'a' <= character <= 'z':
        return chr((ord(character) - ord('a') + shift_value) % 26 + ord('a'))

    if 'A' <= character <= 'Z':
        return chr((ord(character) - ord('A') + shift_value) % 26 + ord('A'))

    return character


def encode_message(message):
    """
    Encodes an entire message using a Caesar-style cipher
    with a shift of 15 characters.
    """
    SHIFT_VALUE = 15
    encoded_characters = []

    for character in message:
        encoded_characters.append(shift_character(character, SHIFT_VALUE))

    return ''.join(encoded_characters)


def display_results(original_message, encoded_message):
    """
    Displays the program output in a clear and user-friendly format.
    """
    print("\n" + "=" * 40)
    print("        MESSAGE ENCODING RESULTS")
    print("=" * 40)
    print(f"Original Message : {original_message}")
    print(f"Encoded Message  : {encoded_message}")
    print("=" * 40)


def main():
    """
    Main program execution.
    """
    print("\nWelcome to the Message Encoder")
    print("This program encodes your message using a 15-character cipher.\n")

    user_message = input("Please enter the message you would like to encode:\n> ")
    encoded_message = encode_message(user_message)

    display_results(user_message, encoded_message)


# Run the program
main()
