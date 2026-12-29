
letter_to_number = {
    'a': '8', 'b': '8', 'c': '8',
    'd': '9', 'e': '9', 'f': '9',
    'g': '4', 'h': '4', 'i': '4',
    'j': '5', 'k': '5', 'l': '5',
    'm': '6', 'n': '6', 'o': '6',
    'p': '1', 'q': '1', 'r': '1', 's': '1',
    't': '2', 'u': '2', 'v': '2',
    'w': '3', 'x': '3', 'y': '3', 'z': '3'
}

number_to_letter = {
    '1': 'A',
    '2': 'R',
    '3': 'E',
    '4': 'Y',
    '5': 'O',
    '6': 'U',
    '7': 'C',
    '8': 'V',
    '9': 'T'
}

def cipher(message):
    result = ""

    for char in message.lower():
        if char in letter_to_number:
            number = letter_to_number[char]
            secret_letter = number_to_letter[number]
            result += secret_letter
        else:
            result += char

    return result


while True:
    message = input("Enter your message: ")
    encrypted = cipher(message)
    print("Encrypted message:", encrypted)

    next_message = input("Next message? (y/n): ").lower()

    if next_message != "y":
        break

print("Cipher program terminated.")

    
