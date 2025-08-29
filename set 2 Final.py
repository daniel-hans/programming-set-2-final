def shift_letter(letter, shift):
    if letter == " ":
        return " "   
    position = ord(letter) - ord("A")
    new_position = (position + shift) % 26
    return chr(new_position + ord("A"))


def caesar_cipher(message, shift):
    result = ""
    for letter in message:
        if letter == " ":
            result += " "
        else:
            position = ord(letter) - ord("A")
            new_position = (position + shift) % 26
            new_letter = chr(new_position + ord("A"))
            result += new_letter
    return result


def shift_by_letter(letter, letter_shift):
    if letter == " ":
        return " "   
    position = ord(letter) - ord("A")
    shift_amount = ord(letter_shift) - ord("A") 
    new_position = (position + shift_amount) % 26
    return chr(new_position + ord("A"))


def vigenere_cipher(message, key):
    result = ""
    key_index = 0
    for letter in message:
        if letter == " ":
            result += " " 
        else:
            key_letter = key[key_index % len(key)]
            result += shift_by_letter(letter, key_letter)
            key_index += 1
    return result


def scytale_cipher(message, shift):
    while len(message) % shift != 0:
        message += "_"
    encoded = ""
    n = len(message)
    for i in range(n):
        index = (i // shift) + (n // shift) * (i % shift)
        encoded += message[index]
    return encoded


def scytale_decipher(message, shift):
    n = len(message)
    rows = n // shift
    decoded = ""
    for j in range(n):
        index = (j % rows) * shift + (j // rows)
        decoded += message[index]
    return decoded

